---
name: azure-functions-typescript
description: "TypeScript guidance for Azure Functions covering async code, Node built-ins, dependencies, endpoint files, and API docs. Use when generating or changing TypeScript Azure Functions APIs and their schemas or README."
---

# Azure Functions TypeScript

## Guidance for Code Generation
- Generate modern TypeScript code for Node.js
- Use `async/await` for asynchronous code
- Whenever possible, use Node.js v22 LTS built-in modules instead of external packages
- Always use Node.js async functions, like `node:fs/promises` instead of `fs` to avoid blocking the event loop
- Ask before adding any extra dependencies to the project
- The API is built using Azure Functions using `@azure/functions@4` package.
- Each endpoint should have its own function file, and use the following naming convention: `src/functions/<resource-name>-<http-verb>.ts`
- When making changes to the API, make sure to update the OpenAPI schema (if it exists) and `README.md` file accordingly.

<!-- Changed by Cheezer AI. -->
