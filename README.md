
#  **Website Article to PDF Converter**

A Python tool that fetches a webpage, cleans the HTML, extracts readable text, and automatically generates a clean PDF with border and title layout.

This project uses:

* **HTMLPreprocessor** → Cleans messy raw HTML before parsing
* **BeautifulSoup** → Extracts readable text
* **FPDF** → Generates the final PDF
* **Regex** → Cleans whitespace and fixes spacing
* **Unicode Normalization** → Converts fancy characters into Latin-1 for FPDF

---

#  **Features**

* Fetches article content directly from any website
* Cleans HTML using your custom **HTMLPreprocessor** module
* Extracts paragraphs using BeautifulSoup
* Removes unwanted whitespace, newlines, and special formatting
* Fixes Unicode characters (`’ “ ” — …`) for FPDF compatibility
* Generates a **beautiful PDF** with:

  * Automatic title
  * Clean paragraph structure
  * Page border on every page

---

#  **Installation**

Your script depends on:

```bash
pip install fpdf bs4 requests
```

---

# 📁 **Important: Install HTMLPreprocessor**

You must **download the `html_preprocessor.py` file** from this profile and repository named (HTML-PRASER) and place it in the same folder as your script.

Then import it like:

```python
from html_preprocessor import HTMLPreprocessor
```

This module handles:

* fetching the URL
* removing scripts, styles, junk tags
* removing inline styles
* fixing HTML entities
* cleaning whitespace
* returning clean HTML for BeautifulSoup

---

#  **Why So Many `joint` Cleaning Steps?**

HTML content from websites is **not clean**. It contains:

* extra whitespace
* newlines
* missing spaces between tags
* curly quotation marks
* em-dashes
* Unicode apostrophes
* invisible formatting characters

To make the text **readable inside a PDF**, we perform multiple normalization steps.

### 1. Join text from `<p>` tags

```python
joint = " ".join(i.get_text(" ", strip=True) for i in para)
```

This extracts text and inserts spaces between nested tags.

---

### 2. Remove messy newlines/tabs

```python
joint = re.sub(r"\s+", " ", joint)
```

This cleans all:

* `\n\n`
* `\t`
* double spaces
* mixed whitespace
  into **a single space**.

---

### 3. Replace Unicode characters (because FPDF is NOT Unicode)

FPDF supports only **latin-1 encoding**.
So characters like:

* `’` (curly apostrophe)
* `“ ”` (curly quotes)
* `— –` (dashes)
* `…` (ellipsis)

cause errors → or turn into `?`.

So we replace them:

```python
joint = joint.replace("’", "'")
joint = joint.replace("“", '"')
joint = joint.replace("”", '"')
joint = joint.replace("–", "-")
joint = joint.replace("—", "-")
joint = joint.replace("…", "...")
```

This makes the text safe for FPDF.

---

### 4. Encode into latin-1 safely

```python
joint = joint.encode("latin-1", "replace").decode("latin-1")
```

This ensures **no Unicode characters slip through** when writing to PDF.

---

#  **How It Works Internally**

### ✔ `HTMLPreprocessor` fetches and cleans HTML

### ✔ BeautifulSoup extracts readable `<p>` text

### ✔ Regex normalizes whitespace

### ✔ Unicode characters replaced for FPDF

### ✔ Text is printed into PDF with border and title

---

#  **Use Cases**

* Converting research articles to PDF
* Saving blog posts offline
* Scraping educational content
* Creating printable cybersecurity articles
* Making your own "Read Later" PDF collection

---

#  **Future Improvements**

You can expand the tool to:

* Detect headings automatically
* Extract authors, dates, or metadata
* Add page numbers in footer
* Build a GUI (Tkinter or Flask)
* Add a download button for PDFs


Just say: **“Future make requirements.txt”**.
