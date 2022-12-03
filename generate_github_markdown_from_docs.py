import os
import re

import bs4
import shutil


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
        soup = bs4.BeautifulSoup(fp.read(), 'html.parser')

        # Remove the header, which tries to change the style.
        soup.html.head.decompose()

        # Remove the footer "Published with MATLAB R2022b" that is appended by MATLAB.
        def is_footer(html_tag):
            return html_tag.has_attr('class') and html_tag['class'][0] == 'footer'
        tag = soup.find(is_footer)
        if tag:
            tag.decompose()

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

    # Write the output file.
    with open(base_filename + '.md', 'w', encoding="utf-8") as outfile:
        outfile.write(soup.prettify())


main()
