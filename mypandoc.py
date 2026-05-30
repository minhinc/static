#!/usr/bin/python3
'''
---
title:
toc-title: "Summary of Sections"
header-includes: |
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
   @media screen and (min-width: 800px) {
    body {
      font-family: "Roboto", -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: #3c3c3c;
      background-color: #f8f9fb;
      max-width: 900px;
      margin: 40px auto;
      padding: 0 20px;
    }
   }

   @media screen and (min-width: 601px) and (max-width: 799px) {
     body {
       padding: 15px 20px;
       box-sizing: border-box;
       font-family: sans-serif;
       line-height: 1.5;
       color: #3c3c3c;
       background-color: #f8f9fb;
     }
   }
   
   @media screen and (max-width: 600px) {
    /* 1. The Mobile "Shield" - Prevents horizontal scrolling */
    html, body {
      max-width: 100%;
      overflow-x: hidden; /* Stops the horizontal wiggle */
      margin: 0;
      padding: 0;
    }

    body {
      padding: 15px; /* Gives text some breathing room on mobile */
      box-sizing: border-box;
      word-wrap: break-word; /* Forces long URLs/words to wrap */
      overflow-wrap: break-word;
      font-family: sans-serif;
      line-height: 1.5;

      color: #3c3c3c;
      background-color: #f8f9fb;
    }

    /* 2. Ensure all elements respect the width */
    * {
      box-sizing: border-box;
    }
   }

   h1, h2, h3 { color: #3f51b5; font-weight: 700; }

   pre:has(code) {
    background-color: #f0f0f0 !important;
    color: #333 !important;
  
    /* Shrink to content width */
    width: -webkit-fit-content;
    width: fit-content;
  
    /* Cap at viewport — no page-level overflow */
    max-width: 100% !important;
    box-sizing: border-box;
  
    /* Scroll inside the block when wider than screen */
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch;
  
    padding: 0.8em 1.2em;
    border-radius: 4px;
    margin: 1em 0;
    font-family: 'Courier New', Courier, monospace;
    font-size: 0.9em;
    line-height: 1.5;
  
    /* Keep lines intact — CRITICAL for ascii/text blocks */
    white-space: pre !important;
  
    /* ↓ These two lines are the fix.
       They cancel out the overflow-wrap: break-word and
       word-wrap: break-word inherited from body on mobile,
       which was causing ascii/text lines to wrap instead of scroll. */
    overflow-wrap: normal !important;
    word-break: normal !important;
  }
  pre code {
    white-space: inherit !important;
    overflow-wrap: normal !important;
    word-break: normal !important;
  }

   
   /* When pandoc uses --highlight-style it wraps pre in div.sourceCode.
      Give the wrapper the same shrink-to-content behaviour so the
      background doesn't stretch across the full page either. */
   div.sourceCode {
     width: -webkit-fit-content;
     width: fit-content;
     max-width: 100%;
     margin: 1em 0;
   }
   
   div.sourceCode pre {
     margin: 0;      /* outer div.sourceCode owns the margin */
   }
   
   /* Prevent the page itself from gaining a horizontal scrollbar
      when a wide code block is present — scrolling stays local. */
   body {
     overflow-x: hidden;
   }
   /* pre sytling */
    
    /* Table of Contents Styling */
    #TOC {
      background: #ffffff;
      padding: 20px;
      border-radius: 8px;
      box-shadow: 0 2px 5px rgba(0,0,0,0.1);
      margin-bottom: 40px;
      line-height:1.4em;
    }
    #TOC ul { list-style: none; padding-left: 15px; }
    #TOC a { font-size:12pt;text-decoration: none; color: #3f51b5; }
    #TOC a:hover { text-decoration: underline; }

    /* Custom Indented Subsection Class */
    .indented-section {
     /* margin-left: 40px;
      border-left: 3px solid #e0e0e0;
      padding-left: 20px; */
      margin-left: 5px;
      padding-left: 2px;
     /* background: #fdfdfd;*/
    }
    
    /* Indent images and tables globally */
    /* img, table { margin-left: 40px; border-radius: 4px; } */
    img, table { margin-left: 10px; border-radius: 2px; }
    table { border-collapse: collapse; background: white; }
    th, td { border: 1px solid #ddd; padding: 8px 12px; }
    th { background-color: #f5f5f5; }
  </style>
  <style>
    img { max-width: 300px; cursor: pointer; transition: 0.3s; display: block; margin: 10px 0; }
    img.expanded { max-width: 100%; cursor: zoom-out; }
    p {font-size:12pt;line-height:1.5em;color:#222222;}
    figcaption {margin-left:10%;font-size:8pt;font-weight:bold}
    #backToTop {
     /* position: fixed; bottom: 20px; right: 20px; display: none; */
      position: fixed; bottom: 5%; right: 5%; display: none; 
      background: #333; color: #fff; border: none; padding: 10px 15px;
      border-radius: 5px; cursor: pointer; z-index: 1000;
    }
  </style>
  <script>
    document.addEventListener("DOMContentLoaded", function() {
      document.querySelectorAll("img").forEach(img => {
        img.onclick = function() { this.classList.toggle("expanded"); };
      });
      const btn = document.createElement("button");
      btn.innerHTML = "↑ Top"; btn.id = "backToTop";
      document.body.appendChild(btn);
      window.onscroll = function() {
        btn.style.display = (window.scrollY > 100) ? "block" : "none";
      };
      btn.onclick = function() { window.scrollTo({ top: 0, behavior: 'smooth' }); };
    });
  </script>
---
'''

import os,sys,re
if len(sys.argv)<2:
 print(f'Usage "mypandoc.py <filename>"\nFor example "mypandoc.py input.md"\nExiting...')
 sys.exit(-1)
opfilename='./output.html' if len(sys.argv)==2 else sys.argv[-1]
if os.path.exists(opfilename):
 print(f'{opfilename} already present, please specify "-o <outoutfilename>" as extra command line option OR press "y" to delete the file {opfilename}')
 if re.search(r'^[y|Y]$',input(f'delete file {opfilename} (y|n)?')):
  os.system(f'rm {opfilename}')
  print(f'Successful. File {opfilename} deleted')
 else:
  sys.exit(-1)
try:
 with open('_tmpfile.txt','w') as file:
  filedata=open(sys.argv[1]).read()
  file.write(re.sub('\s+title\s*:[ \t]*','\n'+'title: "'+re.sub(r'^\s*(.*?)\n.*$',r'\1',filedata,flags=re.DOTALL)+'"',re.sub(r"^.*?'''(.*?)'''.*$",r'\1',open('./mypandoc.py').read(),flags=re.DOTALL),flags=re.DOTALL)+'\n'+re.sub(r'^.*?\s+#','#',re.sub(r'^\s*(?P<id>(?:\d+[.]?)+)(?=\s+\w+)',lambda m:'\n'+'#' * len([x for x in re.split(r'\.',m.group('id')) if x])+" "+m.group('id'),filedata,flags=re.M),flags=re.DOTALL))
 os.system(f'pandoc _tmpfile.txt -s -o {opfilename} --toc --toc-depth=2')
except Exception as e:
 print(f'Exception happened {e=}')
 sys.exit(-1)
print(f'Successfull. Check {opfilename=}')
