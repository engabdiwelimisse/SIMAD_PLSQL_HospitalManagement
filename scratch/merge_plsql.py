import re
import os

def clean_and_extract_sql(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by / to get individual blocks
    blocks = content.split('/')
    clean_blocks = []
    
    for block in blocks:
        block_strip = block.strip()
        if not block_strip:
            continue
            
        # We only want blocks that CREATE OR REPLACE something, or comments associated with them
        # Let's check if the block contains CREATE OR REPLACE (case insensitive)
        if re.search(r'CREATE\s+(?:OR\s+REPLACE\s+)?(?:PROCEDURE|FUNCTION|PACKAGE|TRIGGER)', block_strip, re.IGNORECASE):
            clean_blocks.append(block_strip + '\n/')
            
    return '\n\n'.join(clean_blocks)

def main():
    plsql_dir = 'database/plsql'
    output_file = os.path.join(plsql_dir, '03_plsql.sql')
    
    files_to_merge = [
        os.path.join(plsql_dir, 'package.sql'),
        os.path.join(plsql_dir, 'procedures.sql'),
        os.path.join(plsql_dir, 'functions.sql'),
        os.path.join(plsql_dir, 'triggers.sql'),
    ]
    
    merged_content = []
    
    for file_path in files_to_merge:
        if os.path.exists(file_path):
            print(f"Processing {file_path}...")
            cleaned = clean_and_extract_sql(file_path)
            if cleaned:
                merged_content.append(f"-- ==========================================================\n-- MERGED FROM: {os.path.basename(file_path)}\n-- ==========================================================\n\n" + cleaned)
        else:
            print(f"File not found: {file_path}")
            
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(merged_content))
        
    print(f"Successfully generated: {output_file}")

if __name__ == '__main__':
    main()
