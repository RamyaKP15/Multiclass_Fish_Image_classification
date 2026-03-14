# Fish Image Classification using Deep Learning

## Project Overview
This project focuses on classifying fish images into multiple categories using deep learning models. The goal is to build and compare different deep learning architectures, including a CNN model built from scratch and several pre-trained transfer learning models.

The project also includes deployment of a web application using **Streamlit**, allowing users to upload fish images and receive real-time predictions.

---

## Problem Statement
Fish classification is important for fisheries, marine research, and seafood quality monitoring. Manual classification can be time-consuming and error-prone.

This project uses **Deep Learning and Computer Vision** techniques to automatically classify fish images into predefined categories.

---

## Objectives
- Build a CNN model from scratch for image classification.
- Apply transfer learning using pre-trained deep learning models.
- Compare model performance using evaluation metrics.
- Deploy a real-time image classification application using Streamlit.
- Save the best-performing model for future use.

---

## Dataset

The dataset used in this project contains fish images belonging to **11 different classes**.

### Fish Categories

- animal fish
- animal fish bass
- fish sea_food black_sea_sprat
- fish sea_food gilt_head_bream
- fish sea_food hourse_mackerel
- fish sea_food red_mullet
- fish sea_food red_sea_bream
- fish sea_food sea_bass
- fish sea_food shrimp
- fish sea_food striped_red_mullet
- fish sea_food trout

### Dataset Folder Structure
Fish_Dataset
│
├── train
│ ├── animal_fish
│ ├── animal_fish_bass
│ ├── black_sea_sprat
│ ├── gilt_head_bream
│ ├── hourse_mackerel
│ ├── red_mullet
│ ├── red_sea_bream
│ ├── sea_bass
│ ├── shrimp
│ ├── striped_red_mullet
│ └── trout
│
├── test
│ ├── animal_fish
│ ├── animal_fish_bass
│ ├── black_sea_sprat
│ ├── gilt_head_bream
│ ├── hourse_mackerel
│ ├── red_mullet
│ ├── red_sea_bream
│ ├── sea_bass
│ ├── shrimp
│ ├── striped_red_mullet
│ └── trout


Each folder contains fish images belonging to the respective class.

