#!/usr/bin/env python3
import os
import re

# Chapter information
chapters = [
    {
        'file': 'color-grading.html',
        'title': 'Color Correction & Cinematic Grading',
        'chapter': 'Chapter 3',
        'subtitle': 'DaVinci Resolve Mastery',
        'prev': 'editing-techniques.html',
        'prev_title': 'Professional Editing Techniques',
        'next': 'sound-design.html',
        'next_title': 'Audio Engineering & Sound Design'
    },
    {
        'file': 'sound-design.html',
        'title': 'Audio Engineering & Sound Design',
        'chapter': 'Chapter 4',
        'subtitle': 'Professional Audio Mastery',
        'prev': 'color-grading.html',
        'prev_title': 'Color Correction & Grading',
        'next': 'motion-vfx.html',
        'next_title': 'Motion Graphics & Basic VFX'
    },
    {
        'file': 'motion-vfx.html',
        'title': 'Motion Graphics & Basic VFX',
        'chapter': 'Chapter 5',
        'subtitle': 'After Effects Mastery',
        'prev': 'sound-design.html',
        'prev_title': 'Audio Engineering & Sound Design',
        'next': 'creative-direction.html',
        'next_title': 'Creative Direction & Pre-production'
    },
    {
        'file': 'creative-direction.html',
        'title': 'Creative Direction & Pre-production',
        'chapter': 'Chapter 6',
        'subtitle': 'Creative Storytelling',
        'prev': 'motion-vfx.html',
        'prev_title': 'Motion Graphics & Basic VFX',
        'next': 'typography-graphics.html',
        'next_title': 'Typography, Graphics & Visual Identity'
    },
    {
        'file': 'typography-graphics.html',
        'title': 'Typography, Graphics & Visual Identity',
        'chapter': 'Chapter 7',
        'subtitle': 'Visual Design',
        'prev': 'creative-direction.html',
        'prev_title': 'Creative Direction & Pre-production',
        'next': 'workflow-management.html',
        'next_title': 'Workflow & Project Management'
    },
    {
        'file': 'workflow-management.html',
        'title': 'Workflow & Project Management',
        'chapter': 'Chapter 8',
        'subtitle': 'Professional Organization',
        'prev': 'typography-graphics.html',
        'prev_title': 'Typography, Graphics & Visual Identity',
        'next': 'freelance-strategies.html',
        'next_title': 'Freelance Success & Business Strategies'
    },
    {
        'file': 'freelance-strategies.html',
        'title': 'Freelance Success & Business Strategies',
        'chapter': 'Chapter 9',
        'subtitle': 'Building Your Business',
        'prev': 'workflow-management.html',
        'prev_title': 'Workflow & Project Management',
        'next': 'creative-learning.html',
        'next_title': 'Continuous Learning & Creative Inspiration'
    },
    {
        'file': 'creative-learning.html',
        'title': 'Continuous Learning & Creative Inspiration',
        'chapter': 'Chapter 10',
        'subtitle': 'Growing Your Skills',
        'prev': 'freelance-strategies.html',
        'prev_title': 'Freelance Success & Business Strategies',
        'next': 'appendix.html',
        'next_title': 'Appendix & Asset Links'
    },
    {
        'file': 'appendix.html',
        'title': 'Appendix & Asset Links',
        'chapter': 'Resources',
        'subtitle': 'Tools & References',
        'prev': 'creative-learning.html',
        'prev_title': 'Continuous Learning & Creative Inspiration',
        'next': None,
        'next_title': None
    }
]

def update_chapter_file(chapter_info):
    filename = chapter_info['file']
    
    if not os.path.exists(filename):
        print(f"File {filename} not found!")
        return
    
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the head section
    head_pattern = r'<head>.*?</head>'
    new_head = f'''<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{chapter_info['title']}</title>
    <link rel="stylesheet" href="styles.css">
  </head>'''
    
    content = re.sub(head_pattern, new_head, content, flags=re.DOTALL)
    
    # Extract the body content (everything between <body> and </body>)
    body_match = re.search(r'<body>(.*?)</body>', content, re.DOTALL)
    if not body_match:
        print(f"Could not find body content in {filename}")
        return
    
    body_content = body_match.group(1).strip()
    
    # Remove the old h1 title if it exists
    body_content = re.sub(r'<h1[^>]*>.*?</h1>', '', body_content, flags=re.DOTALL)
    
    # Remove any existing "Next Chapter" sections
    body_content = re.sub(r'<h2>Next Chapter</h2>.*?$', '', body_content, flags=re.DOTALL | re.MULTILINE)
    
    # Clean up any trailing whitespace and ensure content ends properly
    body_content = body_content.strip()
    
    # Build navigation
    nav_links = [f'<a href="index.html">Table of Contents</a>']
    if chapter_info['prev']:
        nav_links.insert(0, f'<a href="{chapter_info["prev"]}">← Previous: {chapter_info["prev_title"]}</a>')
    if chapter_info['next']:
        nav_links.append(f'<a href="{chapter_info["next"]}">Next: {chapter_info["next_title"]} →</a>')
    
    # Create the new body structure
    new_body = f'''<body>
    <div class="container">
      <div class="header">
        <div class="header-content">
          <a href="index.html" class="nav-link">← Back to Table of Contents</a>
          <h1>{chapter_info['title']}</h1>
          <div class="chapter-meta">{chapter_info['chapter']} • {chapter_info['subtitle']}</div>
        </div>
      </div>

      <div class="content">
        {body_content}
      </div>

      <div class="footer-nav">
        {chr(10).join(f'        {link}' for link in nav_links)}
      </div>
    </div>
  </body>'''
    
    # Replace the entire body
    content = re.sub(r'<body>.*?</body>', new_body, content, flags=re.DOTALL)
    
    # Write the updated content back
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Updated {filename}")

# Update all chapter files
for chapter in chapters:
    update_chapter_file(chapter)

print("All files updated successfully!")
