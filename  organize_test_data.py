import os
import shutil
from pathlib import Path
from collections import defaultdict

# Configuration
TEST_DIR = 'DATA/asl_alphabet_test'
TEST_ORGANIZED_DIR = 'DATA/asl_alphabet_test_organized'

print("="*70)
print("ORGANIZING ASL TEST DATA")
print("="*70)

# Create organized directory
os.makedirs(TEST_ORGANIZED_DIR, exist_ok=True)
print(f"\n✓ Created directory: {TEST_ORGANIZED_DIR}")

# Get all image files
image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
all_files = os.listdir(TEST_DIR)
images = [f for f in all_files 
          if os.path.isfile(os.path.join(TEST_DIR, f)) 
          and Path(f).suffix.lower() in image_extensions]

print(f"✓ Found {len(images)} images in {TEST_DIR}")

# Analyze filename patterns
print("\n" + "="*70)
print("ANALYZING FILENAME PATTERNS")
print("="*70)

sample_files = images[:10]
print("Sample filenames:")
for i, fname in enumerate(sample_files, 1):
    print(f"  {i}. {fname}")

# Try to detect the pattern
print("\n💡 Attempting to detect class naming pattern...")

# Common patterns for ASL test data:
# Pattern 1: A_test.jpg, B_test.jpg
# Pattern 2: A1.jpg, A2.jpg, B1.jpg
# Pattern 3: test_A.jpg, test_B.jpg
# Pattern 4: A.jpg, B.jpg

def extract_class_name(filename):
    """Extract class name from filename - handles ASL test format"""
    name_without_ext = Path(filename).stem
    
    # Pattern: Class_test (A_test, B_test, nothing_test, space_test, del_test)
    if '_test' in name_without_ext.lower():
        # Remove '_test' suffix
        class_name = name_without_ext.lower().replace('_test', '')
        
        # Handle special multi-character classes
        if class_name == 'nothing':
            return 'nothing'
        elif class_name == 'space':
            return 'space'
        elif class_name == 'del':
            return 'del'
        else:
            # Single letter class (a, b, c, etc.)
            return class_name.upper()
    
    # Fallback: if underscore exists, take first part
    if '_' in name_without_ext:
        parts = name_without_ext.split('_')
        class_name = parts[0]
        if class_name.lower() in ['nothing', 'space', 'del']:
            return class_name.lower()
        else:
            return class_name.upper()
    
    return None

# Count images per class
class_counts = defaultdict(int)
for img in images:
    class_name = extract_class_name(img)
    if class_name:
        class_counts[class_name] += 1

print("\nDetected classes and counts:")
for class_name in sorted(class_counts.keys()):
    print(f"  {class_name}: {class_counts[class_name]} images")

print(f"\nTotal classes detected: {len(class_counts)}")

# Confirm before proceeding
print("\n" + "="*70)
print("READY TO ORGANIZE")
print("="*70)
print(f"Will organize {len(images)} images into {len(class_counts)} class folders")
print(f"Destination: {TEST_ORGANIZED_DIR}")

# Organize files
print("\n" + "="*70)
print("ORGANIZING FILES...")
print("="*70)

organized_count = 0
skipped_count = 0
class_folders_created = set()

for img_file in images:
    class_name = extract_class_name(img_file)
    
    if class_name is None:
        print(f"⚠️  Skipped (couldn't detect class): {img_file}")
        skipped_count += 1
        continue
    
    # Create class directory
    class_dir = os.path.join(TEST_ORGANIZED_DIR, class_name)
    if class_name not in class_folders_created:
        os.makedirs(class_dir, exist_ok=True)
        class_folders_created.add(class_name)
    
    # Copy file
    src = os.path.join(TEST_DIR, img_file)
    dst = os.path.join(class_dir, img_file)
    
    try:
        shutil.copy2(src, dst)
        organized_count += 1
        
        if organized_count % 500 == 0:
            print(f"  Organized {organized_count}/{len(images)} images...")
    except Exception as e:
        print(f"❌ Error copying {img_file}: {e}")
        skipped_count += 1

print("\n" + "="*70)
print("ORGANIZATION COMPLETE!")
print("="*70)
print(f"✓ Successfully organized: {organized_count} images")
print(f"✓ Class folders created: {len(class_folders_created)}")
if skipped_count > 0:
    print(f"⚠️  Skipped: {skipped_count} images")

print(f"\n📁 Organized test data location: {TEST_ORGANIZED_DIR}")

# Verify organization
print("\n" + "="*70)
print("VERIFICATION")
print("="*70)

for class_name in sorted(class_folders_created):
    class_dir = os.path.join(TEST_ORGANIZED_DIR, class_name)
    num_images = len([f for f in os.listdir(class_dir) 
                     if Path(f).suffix.lower() in image_extensions])
    print(f"  {class_name}: {num_images} images")

print("\n" + "="*70)
print("NEXT STEPS")
print("="*70)
print("Update your training script with:")
print(f"  TEST_DIR = '{TEST_ORGANIZED_DIR}'")
print("\nThen run your training script again!")
print("="*70)