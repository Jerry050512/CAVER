import datasets as D

# The names of all datasets.
DATASETS = dict(
    NEU_TR=D.NEU_RSDDS_AUG_TR,
    NEU_TE=D.NEU_RSDDS_AUG_TE,
)

# The names of the training datasets.
TRAIN_DATASETS = ["NEU_TR"]

# The names of the testing datasets.
TEST_DATASETS = ["NEU_TE"]

# The training settings.
TRAIN = dict(
    # The number of models to be saved.
    checkpoints_num=1,
    # The number of training epochs.
    epochs=40,
    # The batch size of the training dataloader.
    batch_size=8,
    # The number of workers for the training dataloader.
    num_workers=4,
    # The initial learning rate.
    lr=5e-5,
    # The momentum of the optimizer.
    momentum=0.9,
    # The weight decay of the optimizer.
    weight_decay=1e-4,
    # The learning rate decay strategy.
    lr_decay_rate=0.1,
    # The learning rate decay epochs.
    lr_decay_epochs=[30, 35],
    # The random seed of the training.
    seed=42,
    # The fp16 training.
    fp16=False,
    # The resume training.
    resume=False,
)

# The testing settings.
TEST = dict(
    # The batch size of the testing dataloader.
    batch_size=1,
    # The number of workers for the testing dataloader.
    num_workers=4,
    # The random seed of the testing.
    seed=42,
    # The fp16 testing.
    fp16=False,
)