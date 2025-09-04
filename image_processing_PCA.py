import numpy as np
import pandas as pd
import statsmodels.api as sm
import os
from PIL import Image
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler
from sklearn.decomposition import PCA
import plotly.express as px

# Load the 5 images and plot them. Make sure the name of the file is displayed on the title of the relevant image. (4 points)

print()
path = 'landsat_images'
X = []
for imgFile in os.listdir(path):
    if imgFile.endswith('.TIF'):
        my_img = Image.open(os.path.join(path, imgFile))
        my_img_Array = np.array(my_img)
        X.append(my_img_Array)
        fig = px.imshow(my_img_Array, binary_string=True)
        fig.update_layout(title=imgFile)
        # fig.show()
    

X = np.array(X)
print(X.shape)
print()

# Set up a pipeline that scales the values linearly between 0 and 1 and applies PCA such that 5 images from different
# wavelengths are combined to 1 channel data. (2 points)

my_pca_pipeline = Pipeline(
    steps = [
        ('scale', MinMaxScaler()),
        ('pca', PCA(n_components = 1))
    ]
)

X_shaped = X.reshape(X.shape[0], X.shape[1]*X.shape[2])
X_shaped = X_shaped.T
print(X_shaped.shape)

print(my_pca_pipeline.fit(X_shaped))

print()

#  Report the number of features and the number of samples. (2 points)

print('Number of features:' , my_pca_pipeline[-1].n_features_in_)
print('Number of samples:', my_pca_pipeline[-1].n_samples_)

print()

# What are the PCA directions? (2 points)

print('PCA direction:', my_pca_pipeline[-1].components_)

print()

# What is the explained variance ratio when using only this 1 image? (2 points)

print('ratio:', my_pca_pipeline[-1].explained_variance_ratio_)

print()

#  What is the value of the last pixel in the new image? (2 points)

pcaX = my_pca_pipeline.transform(X_shaped)
# X_compressed = my_pca_pipeline.inverse_transform(pcaX)
# print(X_compressed.shape)

fig1 = pcaX.reshape(7651, 7551)
print('Last pixel:', fig1[7650, 7550])

print()

# Display the new image. (6 points)

new_image = px.imshow(fig1, binary_string=True)
new_image.update_layout(title='New Image')
new_image.show()

print()




