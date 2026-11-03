Interactive Geological Borehole Log Generator

Project Overview

The Interactive Geological Borehole Log Generator is a Python-based geological visualization tool developed using "ipywidgets" and "Matplotlib".

The application allows users to enter borehole information, specify lithological intervals, and generate depth-scaled geological logs through an interactive interface.

The project aims to simplify the visualization of borehole lithology data and demonstrate how Python can be applied to geological data management and exploration workflows.

Objectives

- Develop an interactive interface for geological borehole logging.
- Visualize lithological units along borehole depth intervals.
- Automatically calculate the thickness of geological units.
- Apply distinct colours and patterns to different lithologies.
- Introduce basic geological data validation.
- Demonstrate the integration of Python programming and geological engineering.

Features

- Interactive Inputs: Enter borehole identification, total depth, lithology, and depth boundaries.
- Lithological Selection: Select from predefined rock types, including sandstone, shale, granite, basalt, and schist.
- Automated Thickness Calculation: Calculate the thickness of individual geological intervals.
- Geological Visualization: Generate vertical, depth-scaled geological logs.
- Lithology Patterns: Apply different patterns and colours to distinguish geological units.
- Data Validation: Check depth boundaries and prevent invalid interval configurations.

Technologies Used

Technology| Application
Python| Core programming language
Matplotlib| Geological log visualization
IPyWidgets| Interactive user interface
IPython| Notebook display and output management

Installation

Install the required libraries:

pip install ipywidgets pandas matplotlib

The project is designed to run in a Jupyter Notebook environment, including Jupyter Notebook in Visual Studio Code.

How to Use

1. Open the Jupyter Notebook in Visual Studio Code.
2. Import the required Python libraries.
3. Run the widget initialization and interface cells.
4. Enter a borehole identification number.
5. Specify the total borehole depth.
6. Select the lithological units.
7. Enter the corresponding depth boundaries.
8. Click Generate Geological Log.
9. View the generated geological log and calculated interval thicknesses.

Example Application

Consider a hypothetical exploration borehole with a total depth of 100 metres.

Lithology| Start Depth (m)| End Depth (m)| Thickness (m)
Shale| 0| 20| 20
Shale| 20| 25| 5
Granite| 25| 100| 75

The application generates a vertical geological log representing the distribution of these lithological units.

<img width="700" height="1000" alt="BH_image" src="https://github.com/user-attachments/assets/c424dd94-e6aa-453a-8465-d9ef23715b4d" />


Geological Applications

The tool demonstrates how programming can support:

- Geological borehole logging.
- Lithological data visualization.
- Exploration data interpretation.
- Geological data quality control.
- Automated geological reporting workflows.

Current Limitations

- Supports three lithological intervals in its current implementation.
- Requires manual data entry.
- Uses predefined lithology types and visualization patterns.
- Does not yet support importing actual borehole CSV or Excel datasets.
- Does not currently generate 3D drillhole visualizations.

Future Improvements

Planned enhancements include:

- Dynamic addition of lithological intervals.
- CSV and Excel data integration.
- Multi-borehole visualization.
- Improved geological pattern libraries.
- Automated geological log generation from drillhole databases.
- PDF and PNG export functionality.
- Integration with 3D geological modelling workflows.

Project Significance

This project represents an application of Python programming to practical geological engineering workflows.

It forms part of a broader effort to develop a Geological Python Toolkit that integrates geological data processing, visualization, geostatistics, and computational geology.

Author

Philip Oppong Frimpong

Geological Engineering | Python | GIS | Geostatistics | Geological Data Visualization

Project Category: Computational Geology / Geological Engineering

---

Developed as part of an ongoing Geological Python Toolkit learning and development project.
