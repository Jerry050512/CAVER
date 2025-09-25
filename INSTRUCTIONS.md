# Instructions

## Environment Setup

1.  **Create a Conda environment:**
    ```bash
    conda create -n caver python=3.8
    conda activate caver
    ```

2.  **Install PyTorch and TorchVision:**
    ```bash
    conda install pytorch==1.12.1 torchvision==0.13.1 torchaudio==0.12.1 cudatoolkit=11.3 -c pytorch
    ```

3.  **Install other dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Prepare the dataset:**
    - Download the `NEU-RSDDS-AUG` dataset and place it in the `../datasets/` directory relative to the project root.
    - The directory structure should look like this:
      ```
      ../datasets/NEU-RSDDS-AUG/
      ├── Image_train/
      ├── Depth_train/
      ├── GT_train/
      ├── Image_test/
      ├── Depth_test/
      └── GT_test/
      ```

## Training

To start the training, run the following command:

```bash
python main.py --config ./configs/neudataset.py --model-name CAVER_R50D --info neudataset --pretrained ./pretrained/resnet50d.pth
```

- The last checkpoint will be saved to `/hy-tmp/output/checkpoint.pth`.
- The training and testing logs will be saved to `/hy-tmp/output/result.log`.

## Testing

To test the model with the last checkpoint, run the following command:

```bash
python main.py --config ./configs/neudataset.py --model-name CAVER_R50D --info neudataset --load-from /hy-tmp/output/checkpoint.pth --evaluate
```

- The predictions will be saved to `/hy-tmp/output/predictions/`.
- The prediction masks will be saved with the original test image names.