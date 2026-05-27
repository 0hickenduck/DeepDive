import os
import shutil
import datetime

def assemble_swarm(topic_name, output_dir="."):
    """
    Scans for Swarm fragments and assembles them into a structured folder.
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d")
    target_folder = os.path.join(output_dir, f"Swarm_{topic_name}_{timestamp}")
    
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)
        
    # Pattern matching for fragments
    # Naming convention: [Topic]_[Dimension]_[Role].md
    # e.g. BookX_01_Hologram_Miner.md
    
    fragments = [f for f in os.listdir(".") if f.endswith(".md") and ("_Miner" in f or "_Critic" in f or "_Connector" in f)]
    
    index_content = f"# Swarm Index: {topic_name}\n\n> Generated: {timestamp}\n\n## The Fractal Map\n\n"
    
    # Organize by Dimension
    dimensions = {} # { "01_Hologram": ["File1", "File2"] }
    
    for frag in fragments:
        # Move file
        shutil.move(frag, os.path.join(target_folder, frag))
        
        # Parse dimension
        parts = frag.split('_')
        # Heuristic: Find the part that looks like "01", "02" etc or the Dimension name
        # Assuming filename: Topic_01_Hologram_Miner.md
        # We can look for the dimension keywords
        dim_key = "Unknown"
        if "Hologram" in frag: dim_key = "01_Hologram"
        elif "Scalpel" in frag: dim_key = "02_Scalpel"
        elif "Mirror" in frag: dim_key = "03_Mirror"
        # ... add others
        
        if dim_key not in dimensions:
            dimensions[dim_key] = []
        dimensions[dim_key].append(frag)
        
    # Build Index
    sorted_dims = sorted(dimensions.keys())
    for dim in sorted_dims:
        index_content += f"### {dim}\n"
        # Sort by Miner -> Critic -> Connector
        files = sorted(dimensions[dim], key=lambda x: 0 if "Miner" in x else 1 if "Critic" in x else 2)
        for f in files:
            role = "Miner" if "Miner" in f else "Critic" if "Critic" in f else "Connector"
            # Obsidian Transclusion syntax
            index_content += f"#### {role}\n![[{f}]]\n\n"
            
    # Write Index
    with open(os.path.join(target_folder, "00_Swarm_Index.md"), "w", encoding="utf-8") as f:
        f.write(index_content)
        
    print(f"Swarm Assembly Complete. Output: {target_folder}")

if __name__ == "__main__":
    # In production, this would parse CLI args
    import sys
    if len(sys.argv) > 1:
        assemble_swarm(sys.argv[1])
    else:
        print("Usage: python swarm_assembler.py [TopicName]")
