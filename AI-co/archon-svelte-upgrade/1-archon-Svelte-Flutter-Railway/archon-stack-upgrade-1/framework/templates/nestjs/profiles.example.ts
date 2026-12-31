// ILLUSTRATIVE NestJS feature slice (controller + service + policy + spec).
// Split into files in the real project (profiles.controller.ts, profiles.service.ts, ...).
// Verify nestjs-zod API (v5: createZodDto, ZodValidationPipe, ZodSerializerDto, cleanupOpenApiDoc) against installed version.
import { Body, Controller, Get, Injectable, Patch } from '@nestjs/common';
import { ApiOkResponse, ApiTags } from '@nestjs/swagger';
import { createZodDto, ZodSerializerDto } from 'nestjs-zod';
import { ProfileSchema, UpdateProfileSchema } from '@app/contracts'; // composed from the generated Prisma entity schemas
import { CurrentUser, type AuthUser } from '../auth/current-user.decorator';
import { PrismaService } from '../prisma/prisma.service';
import { DomainError } from '../common/domain-error';

class ProfileDto extends createZodDto(ProfileSchema) {}
class UpdateProfileDto extends createZodDto(UpdateProfileSchema) {}

@Injectable()
export class ProfilesPolicy {
  /** Authorization is explicit and testable. A user may only touch their own profile. */
  canUpdate(actor: AuthUser, profileId: string) {
    return actor.id === profileId;
  }
}

@Injectable()
export class ProfilesService {
  constructor(
    private readonly prisma: PrismaService,
    private readonly policy: ProfilesPolicy,
  ) {}

  async getMe(actor: AuthUser) {
    const profile = await this.prisma.profile.findUnique({
      where: { id: actor.id },
      select: { id: true, displayName: true, bio: true, email: true }, // explicit select: no accidental leaks
    });
    if (!profile) throw new DomainError('NotFound', 'common.not_found');
    return profile;
  }

  async updateMe(actor: AuthUser, input: UpdateProfileDto) {
    if (!this.policy.canUpdate(actor, actor.id)) throw new DomainError('Forbidden', 'common.forbidden');
    return this.prisma.profile.update({
      where: { id: actor.id },
      data: input,
      select: { id: true, displayName: true, bio: true, email: true },
    });
  }
}

@ApiTags('profiles')
@Controller({ path: 'profiles', version: '1' }) // private by default via the global AuthGuard
export class ProfilesController {
  constructor(private readonly profiles: ProfilesService) {}

  @Get('me')
  @ApiOkResponse({ type: ProfileDto })
  @ZodSerializerDto(ProfileDto)
  getMe(@CurrentUser() user: AuthUser) {
    return this.profiles.getMe(user);
  }

  @Patch('me')
  @ApiOkResponse({ type: ProfileDto })
  @ZodSerializerDto(ProfileDto)
  updateMe(@CurrentUser() user: AuthUser, @Body() dto: UpdateProfileDto) {
    return this.profiles.updateMe(user, dto);
  }
}
