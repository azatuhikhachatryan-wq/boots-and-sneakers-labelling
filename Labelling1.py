!pip install pigeon-jupyter
!unzip '/Ex_Files_Hands_on_Data_Applied_Machine_Learning.zip' -d '/content/Boots and Sneakers Dataset'
import os
from pigeon import annotate
from IPython.display import display, Image
folder_path = '/content/boot and Sneakers Dataset/Exercise Files/Data Annotation Datasets/Boots and Sneakers Dataset'
image_names = os.listdir(folder_path)
image_paths = [os.path.join(folder_path, image_name) for image_name in image_names]
len(image_paths)
label_options = ['boot', 'sneakers']
annotations = annotate(image_paths, options=label_options,
                       display_fn = lambda filename:display(Image(filename)))
annotations
import pandas as pd
df_annotation = pd.DataFrame(annotations, columns = ['File name', 'Label'])
df_annotation
