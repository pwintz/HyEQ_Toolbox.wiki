import os
import pathlib
import re
import html

import bs4
import shutil

from bs4 import Comment


def main():
    shutil.copytree('../doc/html', '.', dirs_exist_ok=True)

    # For each HTML file in this directory, translate it to a MarkDown file
    # that is compatible with GitHub Wiki's format.
    for filename in os.listdir():
        filename, file_extension = os.path.splitext(filename)
        if file_extension == '.html':
            translate_matlab_html_to_github_wiki_markdown(filename)


def translate_matlab_html_to_github_wiki_markdown(base_filename):

    with open(base_filename + '.html', 'r') as fp:
        soup = bs4.BeautifulSoup(fp.read(), 'html.parser', preserve_whitespace_tags=["tt", "pre", "code"])
        # soup.encode("utf8")

        # Remove the header, which tries to change the style.
        soup.html.head.decompose()

        # Remove the footer "Published with MATLAB R2022b" that is appended by MATLAB.
        def is_footer(html_tag):
            return html_tag.has_attr('class') and html_tag['class'][0] == 'footer'
        tag = soup.find(is_footer)
        if tag:
            tag.decompose()

        # Remove unwanted "span" tags from comment blocks.
        unwanted_span_class_names = ["string", "keyword", "comment"]
        for span_tag in soup.findAll('span'):
            if span_tag.has_attr('class') and span_tag['class'][0] in unwanted_span_class_names:
                span_tag.replace_with(span_tag.string)

        # Translate each link from using calls to "matlab.internal.openHelp()"
        # to relative MediaWiki links.
        for link_tag in soup.findAll('a'):
            href = link_tag.get('href')
            regex_pattern = r"matlab:hybrid\.internal\.openHelp\('(.*?)(\.html)?'\)"
            result = re.match(regex_pattern, href)
            if result:
                relative_url = result.group(1)
                link_text = link_tag.string
                mediawiki_link_code = f"[[{link_text}|{relative_url}]]"
                # Replace the <a>...</a> tag with the the MediaWiki link.
                link_tag.replace_with(mediawiki_link_code)

        # Convert equation images into MathJax.
        # MATLAB stores the LaTeX equations used to generate equation images in the alt text,
        # so we simply replace the image tag for each equation with the alt text, so that
        # GitHub will render the equations using MathJax.
        for img_tag in soup.findAll('img'):
            alt_text = img_tag.get('alt')
            latex_equation_pattern = r"\$(.*?)\$"
            if alt_text:
                is_equation = re.match(latex_equation_pattern, alt_text)
                if is_equation:
                    img_tag.replace_with(alt_text)

        # Delete all comments, in particular the MATLAB source code for the documentation that was included at the end
        # of each HTML file (it was being displayed by GitHub).
        for element in soup(text=lambda text: isinstance(text, Comment)):
            element.extract()

    # Write the output file.
    with open(base_filename + '.md', 'w', encoding="utf-8") as outfile:
        # We use formatter=None to prevent converting "&", "<", etc. into HTML entities (e.g., "&amp;").
        outfile.write(soup.prettify(formatter=None))
        print(f"Wrote output to {base_filename + '.md'}")


main()
