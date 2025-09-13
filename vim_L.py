#!/usr/bin/env python3
"""
Interactive vim Tutorial for Terminal
Learn vim commands through hands-on practice
"""

import os
import subprocess
import sys
import time
import tempfile
import shutil

class VimTutorial:
    def __init__(self):
        self.temp_dir = tempfile.mkdtemp(prefix="vim_tutorial_")
        self.current_lesson = 0
        self.lessons = [
            self.lesson_1_basic_navigation,
            self.lesson_2_editing_basics,
            self.lesson_3_search_replace,
            self.lesson_4_copy_paste,
            self.lesson_5_advanced_editing,
            self.lesson_6_file_operations
        ]
        
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def wait_for_enter(self, message="Press Enter to continue..."):
        input(f"\n{message}")
    
    def create_practice_file(self, filename, content):
        """Create a practice file in temp directory"""
        filepath = os.path.join(self.temp_dir, filename)
        with open(filepath, 'w') as f:
            f.write(content)
        return filepath
    
    def run_vim_command(self, filename, instructions=""):
        """Open vim with a file and show instructions"""
        filepath = os.path.join(self.temp_dir, filename)
        
        print(f"\n{'='*60}")
        print(f"OPENING VIM: {filename}")
        print(f"{'='*60}")
        if instructions:
            print(instructions)
        print("\nPress Enter when ready to open vim...")
        input()
        
        # Open vim
        try:
            subprocess.run(['vim', filepath], check=True)
        except subprocess.CalledProcessError:
            print("Error opening vim. Make sure vim is installed.")
        except FileNotFoundError:
            print("vim not found. Please install vim first.")
            print("On macOS: brew install vim")
            print("On Ubuntu: sudo apt install vim")
            return False
        
        return True
    
    def show_lesson_header(self, lesson_num, title):
        self.clear_screen()
        print(f"""
╔══════════════════════════════════════════════════════════════╗
║                    VIM TUTORIAL - LESSON {lesson_num}                    ║
║                        {title:<32}                ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    def lesson_1_basic_navigation(self):
        """Lesson 1: Basic Navigation and vim Modes"""
        self.show_lesson_header(1, "Basic Navigation & Modes")
        
        print("""
VIM MODES:
- NORMAL MODE: For navigation and commands (default)
- INSERT MODE: For typing text (press 'i' to enter)
- COMMAND MODE: For saving, quitting (press ':' to enter)

BASIC NAVIGATION (in Normal Mode):
- h: Move left
- j: Move down  
- k: Move up
- l: Move right
- w: Jump to next word
- b: Jump to previous word
- 0: Go to beginning of line
- $: Go to end of line
- gg: Go to top of file
- G: Go to bottom of file

ESSENTIAL COMMANDS:
- i: Enter insert mode
- ESC: Return to normal mode
- :w: Save file
- :q: Quit vim
- :wq: Save and quit
- :q!: Quit without saving
""")
        
        # Create practice file
        content = """Welcome to vim!
This is your first practice file.
Try moving around with h, j, k, l keys.
Use w and b to jump between words.
Press 0 to go to line start, $ for line end.
Use gg to go to top, G to go to bottom.

Practice navigating this text!
Remember: ESC goes to normal mode, i enters insert mode.
When you're done exploring, save with :w and quit with :q
"""
        
        self.create_practice_file("lesson1.txt", content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. Navigate using h,j,k,l (arrow keys)
2. Try w and b to jump words
3. Press 0 and $ to go to line start/end  
4. Use gg and G to go to top/bottom
5. Press 'i' to insert text, ESC to go back
6. Save with :w, then quit with :q
"""
        
        if self.run_vim_command("lesson1.txt", instructions):
            self.wait_for_enter("\nGreat! You completed Lesson 1. Press Enter for Lesson 2...")
    
    def lesson_2_editing_basics(self):
        """Lesson 2: Basic Editing"""
        self.show_lesson_header(2, "Basic Text Editing")
        
        print("""
EDITING COMMANDS (in Normal Mode):
- i: Insert before cursor
- a: Insert after cursor
- I: Insert at beginning of line
- A: Insert at end of line
- o: Open new line below
- O: Open new line above
- x: Delete character under cursor
- dd: Delete entire line
- u: Undo last change
- Ctrl+r: Redo

USEFUL COMBINATIONS:
- cw: Change word (delete word and enter insert mode)
- cc: Change entire line
- dw: Delete word
- d$: Delete to end of line
""")
        
        content = """Fix this document using vim editing commands:

Ths is a sentnce with errrs.
Another line that needs fixing
This line is missing a period
          Extra spaces at start
This line needs a word inserted here: ___

Tasks to practice:
1. Fix spelling errors using x and i
2. Add missing punctuation with a
3. Remove extra spaces with x
4. Insert missing words
5. Use o to add new lines
6. Use u to undo mistakes
"""
        
        self.create_practice_file("lesson2.txt", content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. Fix the spelling errors (position cursor, press x to delete, i to insert)
2. Add missing punctuation using 'a' (append)
3. Remove extra spaces with 'x'
4. Insert the missing word where you see ___
5. Use 'o' to add new lines
6. Practice 'u' to undo if you make mistakes
7. Save with :w when done
"""
        
        if self.run_vim_command("lesson2.txt", instructions):
            self.wait_for_enter("\nExcellent! You're mastering editing. Press Enter for Lesson 3...")
    
    def lesson_3_search_replace(self):
        """Lesson 3: Search and Replace"""
        self.show_lesson_header(3, "Search & Replace")
        
        print("""
SEARCH COMMANDS:
- /text: Search forward for 'text'
- ?text: Search backward for 'text'  
- n: Go to next search result
- N: Go to previous search result
- *: Search for word under cursor

REPLACE COMMANDS:
- :s/old/new/: Replace first 'old' with 'new' on current line
- :s/old/new/g: Replace all 'old' with 'new' on current line
- :%s/old/new/g: Replace all 'old' with 'new' in entire file
- :%s/old/new/gc: Replace all with confirmation (y/n for each)

EXAMPLES:
- /hello: Find 'hello'
- :%s/cat/dog/g: Replace all 'cat' with 'dog'
- :%s/\\<word\\>/replacement/g: Replace whole word only
""")
        
        content = """Search and Replace Practice File

The quick brown fox jumps over the lazy dog.
The fox is quick and the dog is lazy.
A fox in the forest met another fox.
The lazy dog sleeps while the fox hunts.

Find and replace practice:
- Replace 'fox' with 'wolf'
- Replace 'dog' with 'cat' 
- Replace 'lazy' with 'sleepy'
- Search for 'quick' and see all occurrences

This file has multiple instances of fox, dog, and lazy.
Use vim's powerful search and replace to change them all!

More text with fox and dog references.
The fox runs fast, the dog walks slow.
"""
        
        self.create_practice_file("lesson3.txt", content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. Search for 'fox' using: /fox
2. Navigate through results with 'n' and 'N'
3. Replace all 'fox' with 'wolf': :%s/fox/wolf/g
4. Replace all 'dog' with 'cat': :%s/dog/cat/g
5. Replace 'lazy' with 'sleepy' with confirmation: :%s/lazy/sleepy/gc
6. Search for 'quick' using: /quick
7. Use * to search for word under cursor
"""
        
        if self.run_vim_command("lesson3.txt", instructions):
            self.wait_for_enter("\nFantastic! Search and replace mastered. Press Enter for Lesson 4...")
    
    def lesson_4_copy_paste(self):
        """Lesson 4: Copy, Cut, and Paste"""
        self.show_lesson_header(4, "Copy, Cut & Paste")
        
        print("""
COPY (YANK) COMMANDS:
- yy: Copy entire line
- yw: Copy word
- y$: Copy to end of line
- y0: Copy to beginning of line
- 5yy: Copy 5 lines

CUT (DELETE) COMMANDS:
- dd: Cut entire line
- dw: Cut word
- d$: Cut to end of line
- x: Cut single character

PASTE COMMANDS:
- p: Paste after cursor/below line
- P: Paste before cursor/above line

VISUAL MODE:
- v: Start visual selection (character-wise)
- V: Start visual selection (line-wise)
- Ctrl+v: Start visual block selection
- After selecting: y to copy, d to cut
""")
        
        content = """Copy and Paste Practice

Line 1: This line should be copied
Line 2: This line will be moved
Line 3: Normal line
Line 4: This line should be duplicated
Line 5: Another line to practice with

Word practice: hello world vim editor

Tasks:
1. Copy line 1 and paste it at the end
2. Cut line 2 and move it after line 4
3. Copy the word "hello" and paste it after "world"
4. Select multiple lines and copy them
5. Create duplicates of line 4

Practice visual selection on this text.
Try selecting words, lines, and blocks.
"""
        
        self.create_practice_file("lesson4.txt", content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. Position cursor on 'Line 1:', press 'yy' to copy line
2. Go to end of file (G), press 'p' to paste
3. Go to 'Line 2:', press 'dd' to cut line
4. Position after 'Line 4:', press 'p' to paste
5. Position cursor on word 'hello', press 'yw' to copy word
6. Position after 'world', press 'p' to paste
7. Try visual mode: press 'V', select lines, press 'y', then 'p'
8. Experiment with 'v' for character selection
"""
        
        if self.run_vim_command("lesson4.txt", instructions):
            self.wait_for_enter("\nGreat job! Copy/paste skills acquired. Press Enter for Lesson 5...")
    
    def lesson_5_advanced_editing(self):
        """Lesson 5: Advanced Editing"""
        self.show_lesson_header(5, "Advanced Editing Techniques")
        
        print("""
ADVANCED EDITING:
- >>: Indent line right
- <<: Indent line left
- =: Auto-indent selection # thing to see later
- J: Join current line with next line
- ~: Toggle case of character
- gU: Make selection uppercase  
- gu: Make selection lowercase

LINE NUMBERS & JUMPING:
- :set number: Show line numbers
- :123: Jump to line 123
- 123G: Jump to line 123
- Ctrl+g: Show current position

MULTIPLE OPERATIONS:
- 5dd: Delete 5 lines
- 3yy: Copy 3 lines
- 10x: Delete 10 characters
- 4w: Move 4 words forward

MARKS & JUMPS:
- ma: Set mark 'a' at current position
- 'a: Jump to mark 'a'
- '': Jump back to previous position
""")
        
        content = """    Advanced Editing Practice File

this line needs proper capitalization
    THIS LINE IS TOO LOUD
        Line with wrong indentation
Normal line here
Another normal line
    Yet another line with indentation issues

Code-like content:
function example() {
return "hello world";
}

    if (condition) {
        console.log("test");
    }

Practice tasks ahead:
1. Fix indentation
2. Change case
3. Join lines
4. Use line numbers
5. Set marks and jump around
"""
        
        self.create_practice_file("lesson5.txt", content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. Turn on line numbers: :set number
2. Jump to line 10: :10 or 10G
3. Fix indentation with >> and <<
4. Change case: select text with 'v', then 'gU' or 'gu'
5. Join lines: position cursor, press 'J'
6. Set a mark: press 'ma' on line 5
7. Move around, then jump back: press 'a
8. Try multiple operations: 3>> (indent 3 lines)
9. Use ~ to toggle character case
"""
        
        if self.run_vim_command("lesson5.txt", instructions):
            self.wait_for_enter("\nAwesome! Advanced techniques learned. Press Enter for final lesson...")
    
    def lesson_6_file_operations(self):
        """Lesson 6: File Operations"""
        self.show_lesson_header(6, "File Operations & Windows")
        
        print("""
FILE OPERATIONS:
- :e filename: Open/edit another file
- :w: Save current file
- :w filename: Save as different name
- :r filename: Read/insert another file
- :q: Quit current file
- :qa: Quit all files

WINDOW OPERATIONS:
- :sp: Split window horizontally
- :vsp: Split window vertically
- Ctrl+w h/j/k/l: Move between windows
- Ctrl+w q: Close current window
- :new: Create new window

BUFFER OPERATIONS:
- :ls: List all open buffers
- :b filename: Switch to buffer
- :bn: Next buffer
- :bp: Previous buffer

HELPFUL COMMANDS:
- :help: Open vim help
- :help command: Get help on specific command
- Ctrl+z: Suspend vim (return with 'fg')
""")
        
        # Create multiple practice files
        file1_content = """File 1: Main Document
This is the main document.
You can switch between files in vim.
Practice opening other files from here.

Use :e lesson6b.txt to open the second file.
Use :sp to split windows.
"""
        
        file2_content = """File 2: Secondary Document
This is the second practice file.
You opened this from the first file!

Try splitting windows to see both files.
Use Ctrl+w followed by arrow keys to move between windows.
"""
        
        self.create_practice_file("lesson6a.txt", file1_content)
        self.create_practice_file("lesson6b.txt", file2_content)
        
        self.wait_for_enter()
        
        instructions = """
PRACTICE TASKS:
1. You'll start with lesson6a.txt
2. Open second file: :e lesson6b.txt  
3. Switch back: :e lesson6a.txt
4. Split window horizontally: :sp
5. Open second file in split: :e lesson6b.txt
6. Move between windows: Ctrl+w then j/k
7. Try vertical split: :vsp
8. List buffers: :ls
9. Practice :w to save, :q to close windows
10. Exit when ready: :qa
"""
        
        if self.run_vim_command("lesson6a.txt", instructions):
            self.congratulations()
    
    def congratulations(self):
        """Final congratulations screen"""
        self.clear_screen()
        print(f"""
╔══════════════════════════════════════════════════════════════╗
║                    🎉 CONGRATULATIONS! 🎉                   ║
║                                                              ║
║              You've completed the VIM Tutorial!              ║
║                                                              ║
║  You now know the essential vim commands for terminal        ║
║  text editing. Keep practicing to build muscle memory!       ║
╚══════════════════════════════════════════════════════════════╝

QUICK REFERENCE CARD:
═══════════════════

MODES:
- ESC: Normal mode    - i: Insert mode    - :: Command mode

NAVIGATION:
- h,j,k,l: Arrow movement    - w,b: Word jumping
- 0,$: Line start/end        - gg,G: File start/end

EDITING:
- x: Delete char    - dd: Delete line    - yy: Copy line
- p: Paste          - u: Undo            - Ctrl+r: Redo

SEARCH:
- /text: Search     - n: Next result     - :%s/old/new/g: Replace all

FILES:
- :w: Save          - :q: Quit           - :wq: Save & quit
- :e file: Open     - :sp: Split window

Keep this reference handy as you continue your vim journey!
Practice regularly to build speed and efficiency.

Happy vimming! 🚀
""")
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up temporary files"""
        try:
            shutil.rmtree(self.temp_dir)
        except Exception as e:
            print(f"Note: Couldn't clean up temp files at {self.temp_dir}: {e}")
    
    def run(self):
        """Run the interactive tutorial"""
        self.clear_screen()
        print("""
╔══════════════════════════════════════════════════════════════╗
║                   INTERACTIVE VIM TUTORIAL                  ║
║                     Terminal Edition                         ║
╚══════════════════════════════════════════════════════════════╝

Welcome to the Interactive vim Tutorial!

This tutorial will teach you vim through hands-on practice.
You'll work with real files and learn by doing.

WHAT YOU'LL LEARN:
1. Basic navigation and modes
2. Text editing fundamentals  
3. Search and replace
4. Copy, cut, and paste
5. Advanced editing techniques
6. File operations

REQUIREMENTS:
- vim must be installed on your system
- Basic terminal knowledge

Ready to become a vim master? Let's begin!
""")
        
        # Check if vim is available
        try:
            subprocess.run(['vim', '--version'], capture_output=True, check=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("\n❌ ERROR: vim is not installed or not found in PATH")
            print("\nPlease install vim:")
            print("- macOS: brew install vim")
            print("- Ubuntu/Debian: sudo apt install vim")
            print("- CentOS/RHEL: sudo yum install vim")
            return
        
        self.wait_for_enter()
        
        # Run all lessons
        for lesson in self.lessons:
            lesson()
        
if __name__ == "__main__":
    try:
        tutorial = VimTutorial()
        tutorial.run()
    except KeyboardInterrupt:
        print("\n\nTutorial interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)
