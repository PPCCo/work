// ESLint flat-config fragment: deterministic Svelte 5 guardrails.
// Merge into eslint.config.js for apps/web:
//   import svelteGuardrails from './eslint.svelte-guardrails.mjs';
//   export default [ ...base, ...svelteGuardrails ];
// Requires: eslint, eslint-plugin-svelte, svelte-eslint-parser, typescript-eslint.
// Verify rule names against the installed eslint-plugin-svelte version.
import svelte from 'eslint-plugin-svelte';
import tsParser from '@typescript-eslint/parser';
import svelteParser from 'svelte-eslint-parser';

const legacySyntax = [
  { selector: "ExportNamedDeclaration > VariableDeclaration[kind='let']",
    message: '`export let` is Svelte 3/4. Use `let { prop } = $props()`.' },
  { selector: "LabeledStatement[label.name='$']",
    message: '`$:` is legacy. Use `$derived` (values) or `$effect` (side effects only).' },
  { selector: "ImportSpecifier[imported.name='createEventDispatcher']",
    message: 'createEventDispatcher is legacy. Use callback props.' },
  { selector: "ImportSpecifier[imported.name=/^(beforeUpdate|afterUpdate)$/]",
    message: 'beforeUpdate/afterUpdate are legacy. Use $effect.pre / $effect.' },
  { selector: "ImportDeclaration[source.value='$app/stores']",
    message: '`$app/stores` is deprecated. Use `$app/state`.' },
  { selector: "ImportDeclaration[source.value='svelte/store']",
    message: 'svelte/store only for state shared across components or library APIs. Prefer $state in *.svelte.ts.' },
  { selector: "Identifier[name=/^\\$\\$(props|restProps|slots)$/]",
    message: '$$props/$$restProps/$$slots are legacy. Use $props().' },
];

export default [
  ...svelte.configs['flat/recommended'],
  {
    files: ['**/*.svelte', '**/*.svelte.ts', '**/*.svelte.js'],
    languageOptions: {
      parser: svelteParser,
      parserOptions: { parser: tsParser, extraFileExtensions: ['.svelte'] },
    },
    rules: {
      'no-restricted-syntax': ['error', ...legacySyntax],
      'svelte/no-at-html-tags': 'error',
      'svelte/require-each-key': 'error',
      'svelte/no-unused-svelte-ignore': 'error',
      'svelte/valid-compile': 'error',
    },
  },
  {
    // Allow stores only in the explicit wrapper layer.
    files: ['**/lib/stores/**', '**/lib/forms/**'],
    rules: {
      'no-restricted-syntax': ['error', ...legacySyntax.filter((r) => !r.selector.includes('svelte/store'))],
    },
  },
];
