// ILLUSTRATIVE API integration test (Vitest + supertest + real Postgres).
// Required cases for EVERY endpoint: success, validation error, 401, cross-tenant/other-user 403/404.
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import request from 'supertest';
import type { INestApplication } from '@nestjs/common';
import { createTestApp, signTestJwt, resetDb, seedProfile } from '../test/helpers'; // project test kit (Testcontainers/Supabase local)

describe('PATCH /v1/profiles/me', () => {
  let app: INestApplication;
  beforeAll(async () => { app = await createTestApp(); });
  afterAll(async () => { await app.close(); });

  it('updates the caller’s own profile', async () => {
    await resetDb();
    const user = await seedProfile({ displayName: 'Old name' });
    const res = await request(app.getHttpServer())
      .patch('/v1/profiles/me')
      .set('Authorization', `Bearer ${await signTestJwt(user.id)}`)
      .send({ displayName: 'New name' })
      .expect(200);
    expect(res.body).toMatchObject({ id: user.id, displayName: 'New name' });
    expect(res.body).not.toHaveProperty('passwordHash'); // serializer strips unknown/private fields
  });

  it('rejects invalid input with problem+json and a stable code', async () => {
    const user = await seedProfile({});
    const res = await request(app.getHttpServer())
      .patch('/v1/profiles/me')
      .set('Authorization', `Bearer ${await signTestJwt(user.id)}`)
      .send({ displayName: 'x' })
      .expect(400);
    expect(res.headers['content-type']).toMatch(/application\/problem\+json/);
    expect(res.body.code).toBe('validation.failed');
  });

  it('requires authentication', async () => {
    await request(app.getHttpServer()).patch('/v1/profiles/me').send({ displayName: 'Valid name' }).expect(401);
  });

  it('cannot modify another user’s profile (id comes from the token, never the body)', async () => {
    const a = await seedProfile({ displayName: 'A user' });
    const b = await seedProfile({ displayName: 'B user' });
    await request(app.getHttpServer())
      .patch('/v1/profiles/me')
      .set('Authorization', `Bearer ${await signTestJwt(a.id)}`)
      .send({ displayName: 'Hijack', id: b.id })
      .expect((r) => expect([200, 400]).toContain(r.status)); // unknown key rejected or ignored — never applied to B
    // assert B unchanged via direct DB read in the real test
  });
});
