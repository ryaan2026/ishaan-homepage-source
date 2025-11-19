import plotly.graph_objects as go
import plotly.io as pio
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os

def create_individual_map(source_state: str, output_dir: str = "temp_images"):
    """
    Generates a single choropleth map for a given source state and saves it as a PNG.
    """
    # Define file paths
    csv_file = f"../output/bfs_{source_state}.txt"
    output_file = os.path.join(output_dir, f"bfs_{source_state}.png")

    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Load the data
    df = pd.read_csv(csv_file)

    # Create the figure object
    fig = go.Figure(data=go.Choropleth(
        locations=df['state'],
        z=df['hops'].astype(float),
        locationmode='USA-states',
        #colorscale='Viridis', # A popular and accessible colorscale
        colorscale= [              # Define a custom colorscale
                [0, 'rgb(255,0,0)'],     # 0% of the scale is red
                [0.2, 'rgb(255,165,0)'], # 20% is orange
                [0.4, 'rgb(255,255,0)'], # 40% is yellow
                [0.6, 'rgb(173,255,47)'],# 60% is green-yellow
                [0.8, 'rgb(0,255,0)'],   # 80% is green
                [1, 'rgb(0,128,0)']      # 100% is dark green
            ],
        colorbar_title="Hops",
        text=df.apply(lambda row: f"{row['state']}<br>Hops: {row['hops']}<br>Predecessor: {row['pred']}", axis=1),
        hoverinfo='text'
    ))

    fig.update_layout(
        title_text=f'BFS from {source_state}',
        title_x=0.5, # Center the title
        geo_scope='usa',
        margin={"r":0,"t":40,"l":0,"b":0} # Trim margins
    )

    # Save the figure to a static image file
    pio.write_image(fig, output_file, width=600, height=450)
    print(f"Generated map for {source_state} at {output_file}")
    return output_file

def create_composite_image(states: list, output_filename: str = "../images/bfs_composite_usa.png"):
    """
    Creates a 2x2 composite image from individual state maps.
    """
    image_files = [create_individual_map(state) for state in states]

    # Create a 2x2 subplot grid with Matplotlib
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    # Flatten axes array for easy iteration
    axes = axes.ravel()

    for i, img_file in enumerate(image_files):
        img = mpimg.imread(img_file)
        axes[i].imshow(img)
        axes[i].axis('off') # Hide the axes

    # Add a main title for the entire figure
    fig.suptitle('BFS Hops from Various Starting States', fontsize=16, fontweight='bold')

    # Adjust layout to prevent titles/plots from overlapping
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # Ensure the output directory exists
    output_dir = os.path.dirname(output_filename)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Save the final composite image
    plt.savefig(output_filename, dpi=150) # Use a good DPI for blog quality
    print(f"\nComposite image saved to {output_filename}")

    # Optional: Clean up temporary individual images
    for img_file in image_files:
        os.remove(img_file)
    os.rmdir("temp_images")
    print("Cleaned up temporary image files.")


if __name__ == "__main__":
    # Ensure the main script has been run and data files exist
    # You might want to call the main() from graphProcessor here if needed
    
    source_states = ['NY', 'CA', 'NE', 'ME']
    create_composite_image(source_states)

