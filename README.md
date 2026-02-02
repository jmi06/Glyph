# Glyph

A lightweight, TeX-inspired markup language written in Python.

## Features

* **TeX-like Syntax:** Uses backslash commands (e.g., `\head`, `\sub`) for structural elements.
* **Parametric Styling:** Supports inline CSS class injection with brackets `[...]`.
* **Text Formatting:** Simple syntax for bold, italics, and underlining.
* **CSS Integration:** Automatically embeds CSS from a default or local config file.



## Installation
To install Glyph system-wide or into your virtual environment, navigate to the project root directory and run:

```bash
pip install .
```

## Usage




### Prerequisites
* Python 3.x


### Running the Converter
Run `glyph` to convert a Glyph file to HTML.

```bash
glyph -c <input_file> -o <output_file>
```

**Arguments:**
* `-c`, `--convert`: Path to the source file to convert.
* `-o`, `--output`: Path for the resulting HTML file.
* `-t`, `--type`: (Optional) Target format type.

## Syntax Guide

### Structure
| Tag | HTML Equivalent | Description |
| :--- | :--- | :--- |
| `\head` | `<h1>` | Main header |
| `\sub` | `<h2>` | Sub-header |
| `\subsub` | `<h3>` | Level 3 header |
| `\subsubsub` | `<h4>` | Level 4 header |
| `\startList` | `<ol>` | Begin an ordered list |
| `\item` | `<li>` | List item |
| `\endList` | `</ol>` | End list |
| `\` or plain text | `<p>` | Standard paragraph |

### Text Formatting
Inline formatting is parsed within text elements:

* **Bold:** `||text||` &rarr; `<strong>text</strong>`
* **Italic:** `//text//` &rarr; `<em>text</em>`
* **Underline:** `__text__` &rarr; `<u>text</u>`
* **Line Break:** `\b` &rarr; `<br>`

### Parameters & Styling
You can pass parameters to elements using `[...]` immediately after the tag. Supported parameters include:
* **Classes:** `center`, `right`, `left`, `n` (numbered headers).
* **List Styles:** `bullet`, `dash`, `starred`, `square` (specific to `\startList`).
* **Colors:** `colour=red` (or any valid CSS color).

**Example:**
```text
\head[center, colour=blue] Title Text
```

### Configuration
The parser looks for a ```glyph.ini``` configuration file to determine the default CSS file.
