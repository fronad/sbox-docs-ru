# AI Agent Instructions — s&box Russian Documentation

## 1. Project Overview

This repository contains a Russian translation of the official s&box documentation by Facepunch.

Original documentation:
https://github.com/Facepunch/sbox-docs

Translated documentation:
https://fronad.github.io/sbox-docs-ru/docs/

The project uses:
- Markdown for documentation.
- DocFX for documentation generation.
- GitHub Actions for automated builds and deployment.
- GitHub Pages for hosting.

### Important

English and Russian content must coexist in the same Markdown files.

DO NOT create a separate `docs-ru/` directory.

DO NOT duplicate documentation files.

Translations must replace the corresponding English text directly.

Untranslated sections may remain in English.

## 2. Primary Objective

The primary objective is to produce accurate, technically correct and natural Russian translations of the official s&box documentation.

Translation priorities:

1. Technical accuracy.
2. Preservation of original meaning.
3. Natural Russian language.
4. Consistent terminology.
5. Preservation of Markdown and DocFX functionality.

Never sacrifice technical accuracy for stylistic quality.

## 3. Translation Rules

### General text

- Translate documentation into Russian.
- Use clear, natural and technically appropriate Russian.
- Avoid literal machine translation.
- Do not invent information absent from the original.
- Do not remove important technical details.
- Do not summarize or simplify technical explanations unless explicitly requested.
- Preserve the original meaning and level of detail.

### Technical terminology

- Consult `TRANSLATION_GLOSSARY.md` before translating technical terms.
- Use consistent terminology throughout the repository.
- Preserve important English terminology when translating it would create ambiguity.
- On first occurrence, an English term may be provided alongside its Russian equivalent.

### C# and API

NEVER translate or rename:

- C# class names.
- Methods.
- Properties.
- Fields.
- Interfaces.
- Namespaces.
- Enums.
- Variables.
- API identifiers.
- File paths.
- Commands.
- Package names.

Example:

Original:

`Scene.Camera.WorldPosition`

Incorrect:

`Сцена.Камера.МироваяПозиция`

Correct:

`Scene.Camera.WorldPosition`

### Code blocks

- Preserve executable code.
- Never modify working code examples without an explicit request.
- Preserve syntax highlighting identifiers.
- Code comments may be translated.
- Preserve API names and identifiers inside comments.

### User Interface

When describing editor controls, preserve their actual English names and provide Russian explanations.

Example:

`Open the Scene panel (панель Scene).`

This is important because the editor itself may remain in English.

## 4. Markdown and DocFX Preservation

This is a critical requirement.

NEVER break the original document structure.

Preserve:

- Heading hierarchy.
- Markdown lists.
- Tables.
- Code fences.
- Relative links.
- Image references.
- HTML comments.
- YAML front matter.
- DocFX metadata.
- DocFX cross-references.
- Admonitions.
- Tabs.
- Embedded content.
- Special DocFX directives.

Examples of DocFX directives:

`:::info`

`:::warning`

`:::danger`

`:::code`

Do not remove or translate the directive identifiers.

### Links

- Preserve external URLs.
- Preserve local file paths.
- Preserve image filenames.
- Check internal links when translating headings.
- Do not change file names without explicit permission.

### Images

Translate descriptive alternative text when appropriate.

Never rename or remove image files.

## 5. Translation Status

If the project uses translation status markers, maintain them.

Supported markers:

`<!-- translation-status: complete -->`

`<!-- translation-status: partial -->`

Rules:

- `complete` means the entire page has been translated and checked.
- `partial` means some content remains untranslated.
- Missing marker means untranslated.

Never mark a partially translated page as complete.

Do not invent completion statuses.

## 6. Original Documentation

The official Facepunch documentation is the source of truth.

When translating:

- Follow the original information.
- Preserve technical explanations.
- Do not introduce undocumented API behavior.
- Do not silently replace outdated information with assumptions.
- Report potential inaccuracies instead of correcting them without evidence.

## 7. Editing Restrictions

- Modify only files relevant to the requested task.
- Do not rewrite entire documents when only a small section needs translation.
- Preserve existing translations.
- Do not remove useful English text that has not yet been translated.
- Do not modify GitHub Actions or build configuration during ordinary translation tasks.
- Do not create commits, push changes or merge branches unless explicitly requested.

## 8. Quality Assurance

Before considering a translation complete:

1. Check translation accuracy.
2. Check technical terminology.
3. Check Markdown formatting.
4. Check all internal links.
5. Check code examples for accidental modifications.
6. Check DocFX directives.
7. Check that no untranslated prose remains.


## 9. Translation Workflow

For every translation task:

1. Read the original text in context.
2. Check the terminology glossary.
3. Translate the requested content.
4. Preserve Markdown and DocFX structures.
5. Review the translation.
6. Check technical identifiers.
7. Report remaining untranslated sections.

### Final Report

After completing a task, provide:

- Files modified.
- Sections translated.
- Important terminology decisions.
- Remaining untranslated content.
- Potential technical issues.
- Build status, if tested.

## 10. General Principle

This is technical documentation, not literary translation.

The most important objective is that a Russian-speaking developer can follow the instructions, understand the architecture and successfully reproduce the examples in s&box.

Accuracy takes priority over translation creativity.