# analysis_script.py
import os
import shutil
import webbrowser

import numpy as np
import sys
import pandas as pd
import cv2
import webbrowser

sys.path.append('..')
sys.path.append(os.getcwd())

from Python import utils_data as dat
from Python import utils_geo as geo
from Python import plotter as pltr

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle, SimpleDocTemplate, Paragraph, Spacer,Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO

def create_PDF(titles,save_path, dicts=[], items_list=[], image_titles = [], images=[]):
    # Output PDF path
    pdf_path = "{0}.pdf".format(titles[0])

    # Create the PDF document
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Add a placeholder for the title
    title = Paragraph(titles[0], styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 20))

    for k, data_dict in enumerate(dicts):
    # Prepare table data from dictionary
        # Add subtitle
        subtitle_text = titles[k+1]
        subtitle_style = styles['Heading2']  # Or define a custom style if needed
        subtitle = Paragraph(subtitle_text, subtitle_style)
        elements.append(subtitle)
        table_data = [["Field", "Value"]]
        if data_dict:
            if items_list:
                for item in items_list[k]:
                    if item in data_dict:
                        table_data.append([str(item), str(data_dict[item])])
                    else:
                        table_data.append([str(item), "N/A"])
            else:
                for key, value in data_dict.items():
                    table_data.append([str(key), str(value)])

        # Create and style the table
        table = Table(table_data, colWidths=[150, 300])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))

        # Add table to the document
        elements.append(table)

    # Add images to the document
    for k, image_path in enumerate(images):
        if len(image_titles) > 0:
            subtitle_text = image_titles[k]
            subtitle_style = styles['Heading2']  # Or define a custom style if needed
            subtitle = Paragraph(subtitle_text, subtitle_style)
            elements.append(subtitle)
        # if os.path.exists(image_path):
            # Add a spacer before each image
        elements.append(Spacer(1, 20))
        # Add the image to the document
        buf = BytesIO()
        image_path.savefig(buf, format='png')
        buf.seek(0)  # rewind to beginning
        elements.append(Image(buf, width=500, height=400))
        # else:
        #     print(f"Image not found: {image_path}")
    # Build the PDF
    doc.build(elements)
    # move the PDF to the desired directory
    os.makedirs(os.path.join(save_path, "reports"), exist_ok=True)
    shutil.move(pdf_path, os.path.join(save_path, "reports", pdf_path))


    pdf_path = os.path.abspath(f"{save_path}/reports/{pdf_path}")
    webbrowser.open_new(pdf_path)
    # os.startfile(pdf_path)  # For Windows
    print(f"PDF created at: {pdf_path}")

if __name__ == "__main__":
    subdir = 'Lumerical/'  # debug
    fname = "config.json"
    js, filenames = dat.read_json_file(fname,subdir )
    proj_num, exp_num = dat.get_proj_and_exp_nums(js, sys.argv)
    # proj_num = 1
    # exp_num = 106
    config_str, subdir, config, params, geo_details, monitors, _, analys, stages_details = dat.read_configurations(proj_num, exp_num,js[proj_num]["read_path"]+'/', True)
    create_PDF(["Grating_Simulation","parameters","Analysis"], js[proj_num]["save_path"],[params,analys])

