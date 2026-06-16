# BOREHOLE LOG VISUALIZER 
import matplotlib.pyplot as plt
import matplotlib.patches as patches

borehole_data = [
    [0,2, "Topsoil", "saddlebrown"],
    [2,5, "Clay", "peru"],
    [5,9, "Sand", "gold"],
    [9,14, "Gravel", "gray"],
    [14,20, "Weathered Granite", "lightcoral"],
    [20,30, "Fresh Granite", "darkred"]
]

# Create figure
fig,ax = plt.subplots(figsize=(4,10))

# plot each layer
for layer in borehole_data:
    top = layer[0]
    bottom = layer[1]
    lithology = layer[2]
    color = layer[3]

    thickness = bottom - top

    rect = patches.Rectangle(
        (0, top),
        1,
        thickness,
        facecolor = color,
        edgecolor = 'black'
    )
    ax.add_patch(rect)

    #Add lithology labels
    ax.text(
        0.5,
        top + thickness / 2,
        lithology,
        ha = 'center',
        va = 'center',
        fontsize = 9,
        color = 'black'
    )

# Formatting
ax.set_xlim(0, 1)
ax.set_ylim(max([x[1] for x in borehole_data]), 0)

ax.set_xticks([])
ax.set_ylabel("Depth (m)")
ax.set_title("Borehole Log")

# Add depth grid
ax.grid(axis='y', linestyle = '--', alpha = 0.5)

plt.tight_layout()
plt.show()