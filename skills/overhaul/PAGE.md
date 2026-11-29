# Page

Every stage ends in one HTML page, written in the user's language, for a reader who has not seen the work and will act from the page alone.

## Building it

- **One file that opens offline**: styles, drawings, fonts and data inside it, no requests to other hosts.
- **Its data rides along**, as JSON in a script element, so the next stage, or a later session, starts from the file alone. It holds the target, kind, decision, wishes, commit and date, and every item under a stable id: a report's findings, proposals, alternatives, open questions, rejected ideas and stages; a deck's cards and standing lines; a plan's packages and ledger.
- **In parts.** Write one part per chapter, stack or phase and join them with a script, in a temporary directory outside the repository.
- **With the harness's own skills** for page design, charts and diagrams, where it has them.
- The later stages take over the report's look: the same colours, type and components.

## How it reads

- A table of contents within reach while reading, on a narrow screen as well as on a wide one.
- Light and dark, following the system.
- Each chapter opens with two or three sentences that give its verdict in numbers. Then comes a table or a drawing before any more prose.
- A list longer than about ten rows is closed until opened, and its heading gives the count.
- Numbers in tables are right-aligned in figures of equal width. A severity is a coloured label that also carries its word.
- Every drawing has a caption that says what to look at.
- A wide table scrolls inside its own box.
- Sketches are drawn in the page, to scale, with the real labels. An interface concept is a mockup of the actual screen. A structure concept is a diagram of the parts and what passes between them.

## Looking at it

Reading the source is not looking. Render the page in a headless browser and look at the pictures:

1. the whole page at desktop width and at phone width, in light and in dark,
2. every drawing on its own, at both widths,
3. for a page that is operated, each kind of interaction, and the console for errors.

Fix what is broken and render again. Done when one full pass shows nothing broken. Where no headless browser can be had, say in the hand-over what you tried, and read the page through against this file.

## Saving it

`overhaul-<target>-<stage>-<date>.html`, where the user says. Otherwise in the user's Downloads folder, or untracked in the working directory where the harness may write nowhere else.

A page that names open security defects with their locations stays out of a public repository until they are closed.

## The hand-over

Reply with:

- the page's absolute path, and that nothing was committed,
- what the stage's own file asks for,
- what was looked at: which widths, themes and browsers, and what only in samples,
- what the checkers corrected, and how much of that you read yourself,
- the page's known defects,
- where the parts and the build script lie, and that a temporary directory does not last,
- what is not verified.
