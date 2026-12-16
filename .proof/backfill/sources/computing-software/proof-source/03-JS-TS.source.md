---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 03-JS-TS.md or promote .proof/backfill/sources/computing-software/proof-source/03-JS-TS.source.md after review"
proof_original: "03-JS-TS.md"
proof_repair_command: "proof backfill 03-JS-TS.md --output-source .proof/backfill/sources/computing-software/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:computing-software:javascript-typescript
kind: guide
module: computing-software
section: computing-software
title: JavaScript & TypeScript - A Layered Guide
status: source-custody
source_custody: partial
current_path: computing/03-JS-TS.md
canonical_path: computing/03-JS-TS.md
backsource_ids: [proof-backfill:computing-software:03-javascript-typescript, git-history:computing-software:03-javascript-typescript]
concepts: [javascript, typescript, ecmascript, module systems, commonjs, esm, tsconfig, runtime environments]
root_concepts: [javascript, typescript]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# JavaScript & TypeScript — A Layered Guide

## The Big Picture

TypeScript checks types in JavaScript programs before the code runs [@computing-source-03].

JavaScript is a runtime language. TypeScript is a compile-time layer on top of it. They are not alternatives — TypeScript *becomes* JavaScript.

```
+------------------------------------------------------------------+
|                    THE JS/TS STACK                               |
|                                                                  |
|  YOU WRITE          YOU BUILD            RUNTIME EXECUTES        |
|  ----------         ----------           -----------------       |
|  TypeScript   -->   TypeScript   -->     JavaScript              |
|  (.ts, .tsx)        Compiler             (.js)                   |
|                     (tsc / esbuild                               |
|                      / babel)            Browser (V8/SpiderMnky) |
|                                          Node.js (V8)            |
|                     Strips all           Deno (V8)               |
|                     type annotations     Bun (JavaScriptCore)    |
|                     Emits plain JS                               |
|                                                                  |
|  TypeScript types NEVER exist at runtime. They are erased.       |
+------------------------------------------------------------------+
```

**The key insight**: TypeScript is a *static analysis tool* that happens to compile. The output is plain JavaScript. If you want to check a type at runtime, you do it yourself with `typeof` or `instanceof` — TypeScript can't help you there.

> **Scope of this guide**: This guide covers the **toolchain and module system** — CJS vs ESM, module resolution algorithms, tsconfig compilation pipeline, declaration file discovery. For JS/TS language features (destructuring, optional chaining, async/await, classes, generics, utility types), see `languages/07-JAVASCRIPT.md` and `languages/08-TYPESCRIPT.md`. The language content below is retained for `target`/`lib` context; the toolchain sections are the primary focus.

---

## JavaScript: What It Actually Is

### The Language vs the Engine vs the Environment

These are three different things that people blur together:

```
  LANGUAGE SPEC (ECMAScript)
  +-------------------------------------------------+
  | Defines: syntax, semantics, built-in objects    |
  | Who sets it: TC39 committee (annual releases)   |
  | ES2015 (ES6), ES2016... ES2024, ES2025...       |
  +-------------------------------------------------+
             |
             | implemented by
             v
  ENGINE (executes the JS)
  +-------------------------------------------------+
  | V8          -- Chrome, Node.js, Deno, Edge      |
  | SpiderMonkey -- Firefox                         |
  | JavaScriptCore -- Safari, Bun                   |
  | Each engine implements the ECMAScript spec.     |
  +-------------------------------------------------+
             |
             | runs inside
             v
  ENVIRONMENT (provides the APIs)
  +-----------------------------+ +-----------------------------+
  | BROWSER                     | | NODE.JS / DENO / BUN        |
  | - window, document, DOM     | | - fs, path, os (file I/O)   |
  | - fetch, XHR                | | - http, net (servers)       |
  | - localStorage, cookies     | | - process, Buffer           |
  | - Web Workers               | | - require() / import()      |
  +-----------------------------+ +-----------------------------+

  JS the language is the same. The environment gives you different APIs.
  fetch() exists in both browser and Node 18+. DOM does not exist in Node.
```

### ECMAScript Versions — What Changed

```
  ES5 (2009)     The baseline. var, prototypes, JSON. Still everywhere.
  ES6/ES2015     The big one. let/const, arrow functions, classes,
                 Promises, modules (import/export), destructuring,
                 template literals, Map/Set, generators.
  ES2016         Array.includes(), ** exponentiation
  ES2017         async/await, Object.entries/values
  ES2018         Object rest/spread, Promise.finally, async iteration
  ES2019         Array.flat(), Object.fromEntries
  ES2020         Optional chaining (?.), nullish coalescing (??),
                 BigInt, Promise.allSettled
  ES2021         Logical assignment (&&=, ||=, ??=), Promise.any
  ES2022         Top-level await, class fields, Array.at()
  ES2023         Array.findLast(), change array (toSorted, toReversed)
  ES2024+        Promise.withResolvers, Object.groupBy, ...
```

When you see `tsconfig.json` saying `"target": "ES2020"`, that controls which of these features TypeScript compiles *down to* vs passes through.

---

## The Module Problem

This is the #1 source of confusion in the JS ecosystem. There are **two incompatible module systems** and the ecosystem is still mid-migration.

### How We Got Here

```
  ORIGINAL JAVASCRIPT (1995-2009)
  No module system at all. One big global scope.
  <script src="jquery.js"></script>  -- jQuery attaches to window.$
  <script src="app.js"></script>     -- app.js reads window.$
  Namespacing was manual: window.MyApp = window.MyApp || {}

          |
          | Node.js arrives (2009)
          v

  COMMONJS (CJS) — Node's solution
  +-----------------------------------------------+
  | const express = require('express')            |
  | const { readFile } = require('fs')            |
  |                                               |
  | module.exports = { myFunction }               |
  | module.exports.name = 'value'                 |
  +-----------------------------------------------+
  Synchronous. Works great on the server (disk is local).
  NOT the browser's native system.
  .js files in Node default to CJS.

          |
          | TC39 standardizes modules in ES2015
          v

  ES MODULES (ESM) — the standard
  +-----------------------------------------------+
  | import express from 'express'                 |
  | import { readFile } from 'fs/promises'        |
  |                                               |
  | export function myFunction() {}               |
  | export default class MyClass {}               |
  +-----------------------------------------------+
  Asynchronous. Works in browsers natively.
  Statically analyzable (bundlers can tree-shake).
  .mjs extension OR "type": "module" in package.json.
```

### CJS vs ESM — Key Differences

```
  +---------------------------+---------------------------+
  |  CommonJS (CJS)           |  ES Modules (ESM)         |
  +---------------------------+---------------------------+
  | require()                 | import                    |
  | module.exports            | export                    |
  | Synchronous               | Asynchronous              |
  | Dynamic (require anywhere)| Static (top of file)      |
  | .js (Node default)        | .mjs or "type":"module"   |
  | exports resolved at       | imports hoisted and        |
  | runtime                   | resolved before execution |
  | No tree-shaking           | Tree-shakeable            |
  | Works in Node             | Works in browser + Node   |
  +---------------------------+---------------------------+

  CJS can require() CJS.
  ESM can import ESM.
  ESM can import CJS (with limitations).
  CJS CANNOT require() ESM (synchronous vs async mismatch).
```

### The Interop Mess

```
  The problem: npm has ~3M packages. Most were written in CJS.
  ESM arrived ~2015. The ecosystem is still transitioning (~2026).

  You will encounter:
  - Pure CJS packages (most legacy)
  - Pure ESM packages (some new packages went ESM-only)
  - Dual-mode packages (ship both CJS + ESM)
  - ESM-only packages that break CJS consumers (pure-esm controversy)

  The error you'll see:
  "ERR_REQUIRE_ESM: require() of ES Module not supported"

  Solutions:
  - Switch your project to ESM ("type":"module" in package.json)
  - Use dynamic import(): const pkg = await import('esm-only-pkg')
  - Find a CJS-compatible alternative
  - Use a bundler (Vite, Webpack) which handles this for you
```

### Module Resolution Algorithm

How does `import x from 'lodash'` actually find the file? The resolution algorithm has two distinct phases:

**Phase 1 — Find the package** (the node_modules walk):

```
  Current file: /project/src/utils/format.ts
  Import: 'lodash'

  Node walks UP the directory tree looking for node_modules/:

  /project/src/utils/node_modules/lodash/   (check — not found)
  /project/src/node_modules/lodash/          (check — not found)
  /project/node_modules/lodash/              (found — stop here)

  This is why node_modules/ can exist at multiple levels
  (monorepos use this for package-level isolation).
```

**Phase 2 — Find the entry point within the package** (the `package.json` fields priority):

```
  /project/node_modules/lodash/package.json
  {
    "name": "lodash",
    "exports": { ... },     <- checked FIRST (Node 12+)
    "module": "lodash.esm.js",  <- bundler hint (not Node-native)
    "main": "lodash.js"     <- fallback for old resolution
  }

  Priority order:
  1. "exports" field  (if present, it is authoritative — "main" is ignored)
  2. "module" field   (bundlers like Vite/Rollup use this; Node ignores it)
  3. "main" field     (legacy fallback — the old way)
```

**The `"exports"` field — conditional exports** (the most important part):

The `"exports"` field lets a package expose different entry points depending on the consumer's environment. This is how dual-mode (CJS + ESM) packages work:

```json
  {
    "name": "my-lib",
    "exports": {
      ".": {
        "import":  "./dist/index.esm.js",   // ESM consumer gets this
        "require": "./dist/index.cjs.js",   // CJS consumer gets this
        "browser": "./dist/index.browser.js" // bundler/browser gets this
      },
      "./utils": {
        "import":  "./dist/utils.esm.js",   // sub-path export
        "require": "./dist/utils.cjs.js"
      }
    }
  }
```

The condition (`"import"` vs `"require"` vs `"browser"`) is matched based on how the caller imported the package and what environment the resolver is targeting. A bundler activates `"browser"` conditions; Node.js native ESM activates `"import"`; CJS `require()` activates `"require"`.

**Relative imports** follow simpler rules:

```
  import './utils'             ->  try ./utils.ts, ./utils.js,
                                   ./utils/index.ts, ./utils/index.js
                                   (extension/index resolution)

  import './utils.js'          ->  exact file — required by Node ESM
                                   (TypeScript still writes .js even for .ts source;
                                    the compiler resolves it to the .ts file)
```

**Why `moduleResolution` matters**: the tsconfig `"moduleResolution"` setting controls which of these resolution algorithms TypeScript's type checker simulates. Get it wrong and TypeScript can't find types for packages that Node/bundler resolves fine — or vice versa. See the `moduleResolution` decision table below.

---

## TypeScript

### What TypeScript Adds

TypeScript is a **strict superset** of JavaScript — all valid JS is valid TS. TypeScript adds:

```
  JAVASCRIPT                      TYPESCRIPT ADDS
  -----------                     ---------------
  function add(a, b) {            function add(a: number, b: number): number {
    return a + b                    return a + b
  }                               }

  No contract. a and b could      Compiler verifies callers pass numbers.
  be strings, objects, undefined. Type error caught before runtime.

  let user = fetchUser()          let user: User = fetchUser()
  user.nme  // typo, silent bug   user.nme  // ERROR: Property 'nme' does
                                            // not exist on type 'User'
```

TypeScript finds an entire class of bugs at *edit time* (in your IDE) and *build time* — before the code ever runs. The types are erased before execution.

### The Type System

#### Primitive Types

```typescript
  let name: string = "Alice"
  let age: number = 42          // int, float, NaN, Infinity — all number
  let active: boolean = true
  let nothing: null = null
  let missing: undefined = undefined
  let id: symbol = Symbol("id")
  let big: bigint = 9007199254740993n

  // Any — the escape hatch (avoid)
  let x: any = "could be anything"

  // Unknown — safer than any (must narrow before use)
  let input: unknown = getInput()
  if (typeof input === "string") input.toUpperCase()  // OK

  // Never — a type that can never occur
  // (unreachable code, exhaustive checks)
```

> **Note**: The following sections cover TypeScript's type system. For structural vs nominal typing intuition and the full type system reference, see `languages/08-TYPESCRIPT.md`. The sections here focus on the `.d.ts` declaration file model and what structural typing means for toolchain interop.

#### Object Types and Interfaces

```typescript
  // Inline type annotation
  let user: { name: string; age: number }

  // Interface (prefer for objects/classes)
  interface User {
    id: number
    name: string
    email?: string      // optional property
    readonly createdAt: Date  // cannot reassign after creation
  }

  // Type alias (prefer for unions, primitives, tuples)
  type UserId = number
  type Status = "active" | "inactive" | "pending"
  type Coordinate = [number, number]   // tuple

  // Interface vs type alias:
  // - interface: can be extended, merged (declaration merging)
  // - type: can express unions, intersections, more complex types
  // - For objects: either works. interface is idiomatic for public APIs.
```

#### Structural Typing — Not Nominal

This is the biggest conceptual shift from C#/.NET:

```
  C# (nominal typing):                TypeScript (structural typing):
  ------------------------            ----------------------------
  class Dog { bark() {} }             interface Canine { bark(): void }
  class Cat { bark() {} }
                                      class Dog { bark() {} }
  void Pet(Dog d) {}                  class Cat { bark() {} }

  Pet(new Cat())  // COMPILE ERROR     function pet(c: Canine) {}
  Cat is not Dog. Name matters.
                                      pet(new Dog())  // OK
                                      pet(new Cat())  // ALSO OK
                                      // Cat has bark() — it satisfies Canine.
                                      // Shape matters, not name.

  TypeScript cares about SHAPE (what properties/methods exist),
  not IDENTITY (what class something was declared as).
```

#### Unions and Intersections

```typescript
  // Union: A OR B
  type StringOrNumber = string | number
  function format(input: string | number): string {
    if (typeof input === "number") return input.toFixed(2)
    return input.trim()
  }

  // Intersection: A AND B (has all properties of both)
  type AdminUser = User & { permissions: string[] }

  // Discriminated union — the pattern for "tagged" types
  type Shape =
    | { kind: "circle"; radius: number }
    | { kind: "rect"; width: number; height: number }

  function area(s: Shape): number {
    switch (s.kind) {
      case "circle": return Math.PI * s.radius ** 2
      case "rect":   return s.width * s.height
    }
  }
  // TypeScript knows in each case branch which type s is.
```

#### Generics

Same concept as C# generics, same angle-bracket syntax:

```typescript
  // Generic function
  function first<T>(arr: T[]): T | undefined {
    return arr[0]
  }
  const n = first([1, 2, 3])   // T inferred as number
  const s = first(["a", "b"])  // T inferred as string

  // Generic interface
  interface Repository<T> {
    findById(id: number): Promise<T>
    save(item: T): Promise<void>
  }

  // Constraint: T must have an id property
  function getById<T extends { id: number }>(items: T[], id: number): T | undefined {
    return items.find(item => item.id === id)
  }
```

#### Utility Types (the built-in toolkit)

```
  Partial<T>       All properties of T made optional.
  Required<T>      All properties of T made required.
  Readonly<T>      All properties of T made readonly.
  Pick<T, K>       Only the listed keys from T.
  Omit<T, K>       T without the listed keys.
  Record<K, V>     Object with keys K and values V.
  Exclude<T, U>    From T, remove types assignable to U.
  Extract<T, U>    From T, keep types assignable to U.
  NonNullable<T>   Remove null and undefined from T.
  ReturnType<F>    The return type of a function.
  Parameters<F>    The parameter types of a function as tuple.
  Awaited<T>       Unwrap a Promise<T> to T.

  Examples:
  type UserPreview = Pick<User, "id" | "name">
  type UpdateUser = Partial<Omit<User, "id" | "createdAt">>
  type Lookup = Record<string, User>
```

---

## tsconfig.json

This file controls the TypeScript compiler. Key settings:

```json
{
  "compilerOptions": {
    // WHERE TO LOOK
    "rootDir": "./src",          // source files live here
    "outDir": "./dist",          // compiled JS goes here

    // WHAT TO TARGET
    "target": "ES2020",          // what JS version to emit
    "module": "ESNext",          // module format in output (ESNext, CommonJS)
    "moduleResolution": "Bundler", // how to resolve imports
                                  // "Bundler" = modern; "Node16" = Node

    // TYPE CHECKING STRICTNESS
    "strict": true,              // enables all strict checks (DO THIS)
    // strict: true is shorthand for:
    //   strictNullChecks         null/undefined are not assignable to other types
    //   strictFunctionTypes      stricter function parameter checking
    //   noImplicitAny            error on implicit any
    //   strictPropertyInitialization  class props must be initialized

    // LIBRARY TYPES (what globals are available)
    "lib": ["ES2020", "DOM"],    // include DOM types for browser code
                                  // omit DOM for Node-only code

    // INTEROP
    "esModuleInterop": true,     // allows default import from CJS modules
    "allowSyntheticDefaultImports": true,

    // PATHS
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]         // path alias: import x from '@/utils'
    },

    // OTHER COMMON
    "declaration": true,         // emit .d.ts files alongside .js
    "sourceMap": true,           // emit .map files for debugging
    "noEmit": true               // type-check only, don't write files
                                  // (when bundler handles compilation)
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### The target vs lib vs module Triangle

```
  target    What ECMAScript syntax the OUTPUT uses.
            "ES2017" -> async/await emitted as-is (supported since 2017)
            "ES5"    -> async/await compiled down to generators (verbose)

  lib       What type definitions are available for your SOURCE code.
            Affects what the type checker knows about.
            "DOM" -> window, document, fetch are typed
            "ESNext" -> latest built-ins are typed

  module    What module FORMAT the output uses.
            "CommonJS" -> require/module.exports (Node.js classic)
            "ESNext"   -> import/export (bundlers, modern Node)
            "NodeNext" -> Node.js 12+ native ESM with .js extensions

  Typical combos:
  Browser app (via bundler):  target:ES2020, lib:[ES2020,DOM], module:ESNext
  Node.js app:                target:ES2022, lib:[ES2022],     module:NodeNext
  Library (dual output):      Two tsconfig files, one per output format
```

### `moduleResolution` Decision Table

`moduleResolution` tells TypeScript's type checker which file-finding algorithm to simulate. It does not affect your runtime — that's determined by Node/bundler. But it must match your runtime's behavior or TypeScript will fail to find types for packages it should find (or incorrectly accept imports that will break at runtime).

| Value | Pair with | Resolution behavior | Key restriction |
|---|---|---|---|
| `"Node"` | Legacy Node.js / old Webpack | Old Node CJS algorithm. Ignores `package.json` `"exports"` field entirely. Allows extensionless imports. | Do not use for new projects. Won't resolve conditional exports or sub-path exports. |
| `"Node16"` | Node.js 16+ native ESM or CJS | Respects `"exports"` field and conditional exports. **Requires explicit `.js` file extensions** in relative imports (even when source is `.ts`). Enforces ESM/CJS boundary. | Extension requirement surprises TS devs. Use when targeting Node.js native ESM. |
| `"NodeNext"` | Node.js current (same as Node16, evolves with Node) | Same as `Node16` today. Tracks Node's resolution semantics as they evolve. | Use this instead of `Node16` for forward compatibility on Node.js projects. |
| `"Bundler"` | Vite, esbuild, Rollup, webpack 5 | Respects `"exports"` field. Allows extensionless imports (bundler handles extension resolution). Does not enforce the `.js` extension rule. | Bundler must be present — this mode assumes a bundler resolves the final paths. Wrong choice for direct Node.js execution without a bundler. |

```
  Which moduleResolution should I use?

  Writing code that runs in Node.js natively (no bundler)?
  +-- Node.js 12+?  --> "NodeNext"
  +-- Very old Node? --> "Node" (legacy, accept the limitation)

  Writing code for a browser/bundler project (Vite, webpack, etc.)?
  --> "Bundler" (modern choice)
  --> "Node" only if using Webpack 4 / very old toolchain

  Writing a library that ships to npm?
  --> "NodeNext" (most compatible; enforces .js extensions in your source)
  --> If dual CJS+ESM: two tsconfig files, one per output format

  Why Node16/NodeNext require .js extensions in source:
  import { foo } from './utils'     // ERROR with NodeNext
  import { foo } from './utils.js'  // OK  (TypeScript resolves to utils.ts)

  The .js extension in the import = the extension that will exist at runtime.
  TypeScript lets you write .js in source and resolves to the .ts file.
  Bundler mode doesn't require this because the bundler handles the mapping.
```

---

## The Compilation Pipeline

```
  SOURCE               TOOL CHAIN                    OUTPUT
  ------               ----------                    ------

  .ts / .tsx           tsc (TypeScript compiler)     .js + .d.ts + .map
                         |
                         | Type checking (slow-ish)
                         | Code transformation
                         v

  .ts / .tsx           esbuild / SWC                 .js only (no type check)
                         |
                         | Strip types, transform syntax
                         | No type checking — 10-100x faster
                         v

  .ts / .tsx           Babel + @babel/preset-typescript  .js only
                         |
                         | Strip types, transform syntax
                         | No type checking
                         v

  .js (bundled)        Vite / Webpack / Rollup       single .js bundle
  .js (multiple)       (uses esbuild/SWC internally)
```

### Why Two Steps?

```
  Many modern projects split the work:

  TYPE CHECKING          COMPILATION / BUNDLING
  -----------            ----------------------
  tsc --noEmit           esbuild / Vite / SWC
  (just checks types,    (transforms fast, no type check)
   no output)

  Run in parallel in CI:
  +-- tsc --noEmit   --> pass/fail (type errors)
  +-- vite build     --> dist/ (your app bundle)

  This is because esbuild is 10-100x faster than tsc for transformation.
  You get fast builds AND type safety — just not from the same tool.
```

### Declaration Files (.d.ts)

```
  .d.ts files are type information ONLY — no runtime code.

  When you npm install a library, you need its types.
  Three scenarios:

  1. Library ships its own types:
     package.json has "types" field pointing to a .d.ts
     e.g., TypeScript itself, Zod, Prisma

  2. Types in @types/* package:
     npm install --save-dev @types/express
     npm install --save-dev @types/node
     Maintained by DefinitelyTyped (community repo)
     ~10,000 packages covered

  3. No types available:
     Add: declare module 'that-old-package'   in a .d.ts file
     TypeScript treats it as any — no type checking.

  DefinitelyTyped is the @types/* registry.
  It's like NuGet for type stubs. Before TypeScript was popular,
  most packages didn't ship types — @types/* filled the gap.
```

---

## JavaScript Runtime Features You Use Daily

> **Note**: The following runtime features (async/await, destructuring, optional chaining, classes) are language-level content covered in `languages/07-JAVASCRIPT.md`. They appear here for tsconfig `target` context — understanding which features TypeScript will downlevel-compile vs emit as-is. If the runtime supports the feature natively (per the `target` setting), TypeScript passes it through unchanged; if not, it emits a polyfill or transform.

### Async / Await

```javascript
  // Promises (ES2015) — the foundation
  fetchUser(id)
    .then(user => fetchPosts(user.id))
    .then(posts => render(posts))
    .catch(err => console.error(err))

  // async/await (ES2017) — syntactic sugar over Promises
  async function loadUserPosts(id: number) {
    try {
      const user = await fetchUser(id)       // unwrap Promise<User>
      const posts = await fetchPosts(user.id) // unwrap Promise<Post[]>
      render(posts)
    } catch (err) {
      console.error(err)
    }
  }
  // Same execution model. async functions return a Promise.
  // await pauses the async function (not the thread).
  // Node.js is single-threaded — await yields the event loop.

  // Parallel fetches:
  const [user, config] = await Promise.all([fetchUser(id), fetchConfig()])
```

### Destructuring and Spread

```javascript
  // Object destructuring
  const { name, age, email = "none" } = user   // default value
  const { name: userName } = user              // rename

  // Array destructuring
  const [first, second, ...rest] = items
  const [, , third] = items                    // skip elements

  // Spread — copy/merge objects
  const updated = { ...user, age: 53 }         // shallow merge
  const combined = [...arr1, ...arr2]

  // In function params
  function greet({ name, age }: User) { }
```

### Optional Chaining and Nullish Coalescing

```javascript
  // Before (ES5 era)
  const city = user && user.address && user.address.city

  // Optional chaining (?.) — ES2020
  const city = user?.address?.city   // undefined if any step is null/undefined
  const len  = arr?.length
  const val  = obj?.method?.()       // optional method call

  // Nullish coalescing (??) — ES2020
  // Like ||, but only falls back on null/undefined (not 0, "", false)
  const name = user.name ?? "Anonymous"
  const count = result.count ?? 0

  // Compare:
  const a = "" || "default"    // "default" (empty string is falsy)
  const b = "" ?? "default"    // "" (?? only catches null/undefined)
```

### Classes

```javascript
  // ES2015 class syntax (syntactic sugar over prototypes)
  class Animal {
    #name: string              // Private field (ES2022, hard private)
    protected type: string     // TypeScript access modifier

    constructor(name: string, type: string) {
      this.#name = name
      this.type = type
    }

    get name() { return this.#name }  // getter

    speak(): string {
      return `${this.#name} makes a sound`
    }
  }

  class Dog extends Animal {
    constructor(name: string) {
      super(name, "dog")
    }

    speak(): string {             // override
      return `${this.name} barks`
    }
  }

  // TypeScript access modifiers:
  // public (default) — accessible everywhere
  // private — class only (TypeScript enforced, not JS runtime)
  // protected — class + subclasses
  // #field — JS runtime private (truly private, even at runtime)
  // readonly — assign once
```

---

## Common Confusion Points

### "TypeScript says it's fine but it crashes at runtime"

```
  TypeScript checks types at compile time against the DECLARED types.
  Runtime data (API responses, user input) is untyped.

  interface User { name: string; age: number }
  const data: User = await fetch('/api/user').then(r => r.json())
  // TypeScript trusts your assertion. If the API returns { name: null },
  // TypeScript won't catch it — the cast is yours to verify.

  Solutions:
  - Zod, Valibot — parse and validate at runtime with type inference
  - Type guards — write runtime checks that TypeScript understands
  function isUser(x: unknown): x is User {
    return typeof x === 'object' && x !== null && 'name' in x
  }
```

### "Cannot use import statement in a module" (Node.js)

```
  Node.js defaults to CommonJS. You wrote ESM syntax.

  Fix options:
  1. Rename file to .mjs
  2. Add "type": "module" to package.json
  3. Use require() instead (CJS)
  4. Use a bundler/transpiler that handles it for you
```

### "Type 'string' is not assignable to type 'never'"

```
  You narrowed a union type so much that nothing is left.
  Often seen in exhaustive switch statements or when a type
  has been overconstrained.

  type Status = "active" | "inactive"
  function handle(s: Status) {
    if (s === "active") { ... }
    if (s === "inactive") { ... }
    // here: s is type 'never' — all cases handled
    const _check: never = s  // exhaustiveness check pattern
  }
```

### "Property does not exist on type {}"

```
  You declared something as {} or object — too broad.

  const config: {} = getConfig()
  config.apiUrl  // ERROR: {} has no properties TypeScript knows about

  Fix: use a proper interface/type, or unknown with narrowing, or Record<string, unknown>
```

### "any vs unknown — what's the difference?"

```
  any       Opts out of type checking entirely.
            TypeScript won't check what you do with it.
            Use as last resort (JS migration, untyped library).

  unknown   Type-safe "I don't know yet."
            You MUST narrow before using.
            if (typeof x === 'string') x.toUpperCase()  // OK
            x.toUpperCase()  // ERROR: must narrow first

  unknown is any's safer cousin. Prefer unknown in APIs you control.
```

### "interface vs type — when to use which?"

```
  interface:
  - Best for object shapes (especially public API surfaces)
  - Supports extends (inheritance)
  - Supports declaration merging (libraries augment them)
  - Familiar to OOP developers

  type:
  - Required for unions: type Result = Success | Failure
  - Required for tuples: type Point = [number, number]
  - Better for mapped/conditional types (advanced)
  - More flexible for composition

  Rule of thumb for 80% of cases:
  - Objects/classes → interface
  - Unions/aliases/complex → type
  - Either works for simple objects — be consistent per codebase
```

---

## Old World → New World Bridge

| .NET / C# concept | JavaScript / TypeScript equivalent | Notes |
|---|---|---|
| `int`, `string`, `bool`, `double` | `number`, `string`, `boolean` | JS has one numeric type |
| `null`, `Nullable<T>` | `null`, `undefined`, `T \| null` | JS has both null AND undefined |
| `object` | `object`, `{}`, `unknown` | Avoid `{}` and `object` — use `unknown` |
| Class with access modifiers | Same syntax in TS | `private` is compile-time only unless using `#` |
| Generics `List<T>` | `Array<T>` or `T[]` | Same concept |
| `interface` (nominal) | `interface` (structural) | Shape matters in TS, not class name |
| `async Task<T>` | `async function(): Promise<T>` | Same concept, different syntax |
| `IEnumerable<T>` | `Iterable<T>`, `Generator` | Iterators/generators |
| `var` (inferred) | `const`/`let` with inference | Prefer `const`, use `let` when reassigning |
| LINQ | Array methods: `.map()`, `.filter()`, `.reduce()`, `.find()` | Chained; no lazy eval by default |
| `using` (IDisposable) | `try/finally` or `using` (stage 3 proposal, TS 5.2+) | `await using` for async resources |
| `enum` | TS `enum`, or string union `"a" \| "b"` | String unions are preferred — enums have footguns |
| `Assembly`, `.dll` | npm package, `.js` module | |
| `.csproj` | `package.json` | |
| MSBuild → `bin/Release` | `tsc` / bundler → `dist/` | |
| XML doc comments `///` | JSDoc `/** */` or just TypeScript types | TS types are the primary docs |
| NuGet `packages.lock.json` | `package-lock.json` / `pnpm-lock.yaml` | Same purpose |

---

## Cross-References

- `computing/04-BUILD.md` — transpilation, bundling, and build pipeline context.
- `computing/05-FRONTEND.md` — browser application surface where JS/TS dominates.
- `programming-language-theory/02-TYPE-THEORY.md` — type-system concepts behind TypeScript.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Type-safety need | Use TypeScript with `strict`, clear module settings, and no untyped boundary leaks. | TypeScript protects compile-time shapes, not runtime data. |
| Type-checking pipeline | Run `tsc --noEmit` separately from bundler transpilation. | Fast emit tools do not replace semantic type checking. |
| Fast transpilation | Compare esbuild, SWC, Babel, target syntax, source maps, and plugin needs. | Speed gains can drop type checking and transform compatibility. |
| Shared package types | Use declarations, project references, or a shared types package with version discipline. | Shared types become API surface and need compatibility rules. |
| API response typing | Pair interfaces/types with runtime validation such as Zod at the boundary. | Trusting JSON to match TypeScript is a common production bug. |
| Null handling | Enable strict null checks and model optional/nullable values explicitly. | Optional property, `undefined`, and `null` are different contracts. |
| Missing library types | Check bundled types, DefinitelyTyped, ambient declarations, and maintenance status. | `@types` can lag the library version. |
| Variant values | Use unions, discriminants, exhaustiveness checks, and narrowing. | Broad unions without discriminants can become hard to reason about. |
| Browser vs Node target | Align `lib`, module resolution, globals, bundler, and runtime APIs. | Including `"DOM"` can hide accidental browser-only assumptions in Node code. |
| ESM/CJS interop | Check package `"type"`, file extension, export map, `esModuleInterop`, and runtime loader. | Module syntax and runtime module format are related but not identical. |
