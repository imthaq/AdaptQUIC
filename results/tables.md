# Auto-generated result tables

## Dataset / splits

Classes: 79 (57 base / 22 novel).

| split      |   flows |   classes |
|:-----------|--------:|----------:|
| b44_test   |   10092 |        57 |
| b44_train  |   47106 |        57 |
| b44_val    |   10095 |        57 |
| b45_eval   |   13332 |        57 |
| b45_stream |   13331 |        57 |
| b46_eval   |   13440 |        57 |
| b46_stream |   13442 |        57 |
| b47_eval   |   13114 |        57 |
| b47_stream |   13113 |        57 |
| n44_test   |    3561 |        22 |
| n44_train  |    8305 |        22 |
| n45        |    4400 |        22 |
| n46        |    4388 |        22 |
| n47        |    4400 |        22 |

## Baselines (closed set; mean ± sd over seeds)

| method          | setting   | accuracy      | kappa         | macro_f1      |
|:----------------|:----------|:--------------|:--------------|:--------------|
| adaptquic_proto | b44_test  | 0.758 ± 0.005 | 0.753 ± 0.005 | 0.728 ± 0.007 |
| adaptquic_proto | b45_eval  | 0.673 ± 0.004 | 0.667 ± 0.004 | 0.671 ± 0.004 |
| adaptquic_proto | b46_eval  | 0.615 ± 0.005 | 0.609 ± 0.005 | 0.591 ± 0.005 |
| adaptquic_proto | b47_eval  | 0.672 ± 0.003 | 0.665 ± 0.003 | 0.665 ± 0.004 |
| arcface_knn     | b44_test  | 0.765 ± 0.003 | 0.760 ± 0.003 | 0.729 ± 0.004 |
| arcface_knn     | b45_eval  | 0.672 ± 0.003 | 0.666 ± 0.003 | 0.664 ± 0.003 |
| arcface_knn     | b46_eval  | 0.623 ± 0.004 | 0.616 ± 0.004 | 0.587 ± 0.004 |
| arcface_knn     | b47_eval  | 0.673 ± 0.005 | 0.667 ± 0.005 | 0.660 ± 0.005 |
| cnn1d_e9        | b44_test  | 0.587 ± 0.005 | 0.578 ± 0.005 | 0.526 ± 0.006 |
| cnn1d_e9        | b45_eval  | 0.491 ± 0.005 | 0.481 ± 0.006 | 0.466 ± 0.006 |
| cnn1d_e9        | b46_eval  | 0.461 ± 0.004 | 0.451 ± 0.005 | 0.425 ± 0.007 |
| cnn1d_e9        | b47_eval  | 0.490 ± 0.008 | 0.480 ± 0.008 | 0.459 ± 0.009 |
| hgb             | b44_test  | 0.737 ± 0.009 | 0.731 ± 0.009 | 0.684 ± 0.010 |
| hgb             | b45_eval  | 0.633 ± 0.008 | 0.626 ± 0.009 | 0.620 ± 0.009 |
| hgb             | b46_eval  | 0.558 ± 0.006 | 0.550 ± 0.007 | 0.527 ± 0.005 |
| hgb             | b47_eval  | 0.611 ± 0.007 | 0.603 ± 0.008 | 0.595 ± 0.008 |
| mlp             | b44_test  | 0.716 ± 0.005 | 0.710 ± 0.005 | 0.676 ± 0.005 |
| mlp             | b45_eval  | 0.625 ± 0.004 | 0.618 ± 0.004 | 0.615 ± 0.004 |
| mlp             | b46_eval  | 0.578 ± 0.006 | 0.570 ± 0.006 | 0.541 ± 0.005 |
| mlp             | b47_eval  | 0.624 ± 0.004 | 0.617 ± 0.005 | 0.607 ± 0.005 |
| resnet_ce       | b44_test  | 0.788 ± 0.006 | 0.783 ± 0.006 | 0.753 ± 0.009 |
| resnet_ce       | b45_eval  | 0.699 ± 0.007 | 0.694 ± 0.007 | 0.690 ± 0.008 |
| resnet_ce       | b46_eval  | 0.644 ± 0.006 | 0.637 ± 0.006 | 0.607 ± 0.007 |
| resnet_ce       | b47_eval  | 0.697 ± 0.007 | 0.691 ± 0.007 | 0.683 ± 0.009 |
| rf              | b44_test  | 0.717 ± 0.002 | 0.711 ± 0.002 | 0.676 ± 0.003 |
| rf              | b45_eval  | 0.604 ± 0.000 | 0.596 ± 0.000 | 0.592 ± 0.001 |
| rf              | b46_eval  | 0.562 ± 0.001 | 0.553 ± 0.001 | 0.528 ± 0.001 |
| rf              | b47_eval  | 0.597 ± 0.001 | 0.589 ± 0.001 | 0.582 ± 0.001 |
| rf_raw          | b44_test  | 0.803 ± 0.002 | 0.799 ± 0.002 | 0.764 ± 0.002 |
| rf_raw          | b45_eval  | 0.694 ± 0.001 | 0.688 ± 0.001 | 0.684 ± 0.001 |
| rf_raw          | b46_eval  | 0.633 ± 0.002 | 0.626 ± 0.002 | 0.593 ± 0.002 |
| rf_raw          | b47_eval  | 0.680 ± 0.002 | 0.674 ± 0.002 | 0.668 ± 0.002 |

## X1: random vs forward-chained split

| method    | setting      | f1_gap        | macro_f1      |
|:----------|:-------------|:--------------|:--------------|
| adaptquic | gap          | 0.048 ± 0.005 | nan           |
| adaptquic | random       | nan           | 0.691 ± 0.003 |
| adaptquic | temporal_w45 | nan           | 0.671 ± 0.004 |
| adaptquic | temporal_w46 | nan           | 0.591 ± 0.005 |
| adaptquic | temporal_w47 | nan           | 0.665 ± 0.004 |
| rf        | gap          | 0.072 ± 0.002 | nan           |
| rf        | random       | nan           | 0.639 ± 0.002 |
| rf        | temporal_w45 | nan           | 0.592 ± 0.001 |
| rf        | temporal_w46 | nan           | 0.528 ± 0.001 |
| rf        | temporal_w47 | nan           | 0.582 ± 0.001 |

## X2: few-shot macro-F1

| method           | setting      | macro_f1      |
|:-----------------|:-------------|:--------------|
| adaptquic        | 5way_k1      | 0.699 ± 0.007 |
| adaptquic        | 5way_k10     | 0.844 ± 0.004 |
| adaptquic        | 5way_k10_w46 | 0.700 ± 0.009 |
| adaptquic        | 5way_k15     | 0.850 ± 0.007 |
| adaptquic        | 5way_k15_w46 | 0.704 ± 0.010 |
| adaptquic        | 5way_k1_w46  | 0.595 ± 0.012 |
| adaptquic        | 5way_k3      | 0.797 ± 0.008 |
| adaptquic        | 5way_k3_w46  | 0.665 ± 0.008 |
| adaptquic        | 5way_k5      | 0.820 ± 0.004 |
| adaptquic        | 5way_k5_w46  | 0.685 ± 0.007 |
| adaptquic        | all_k1       | 0.407 ± 0.010 |
| adaptquic        | all_k10      | 0.578 ± 0.013 |
| adaptquic        | all_k15      | 0.590 ± 0.013 |
| adaptquic        | all_k3       | 0.512 ± 0.010 |
| adaptquic        | all_k5       | 0.546 ± 0.011 |
| ce_proto         | 5way_k1      | 0.688 ± 0.011 |
| ce_proto         | 5way_k10     | 0.836 ± 0.006 |
| ce_proto         | 5way_k10_w46 | 0.722 ± 0.008 |
| ce_proto         | 5way_k15     | 0.845 ± 0.006 |
| ce_proto         | 5way_k15_w46 | 0.727 ± 0.009 |
| ce_proto         | 5way_k1_w46  | 0.583 ± 0.010 |
| ce_proto         | 5way_k3      | 0.785 ± 0.009 |
| ce_proto         | 5way_k3_w46  | 0.671 ± 0.010 |
| ce_proto         | 5way_k5      | 0.813 ± 0.006 |
| ce_proto         | 5way_k5_w46  | 0.697 ± 0.009 |
| ce_proto         | all_k1       | 0.401 ± 0.006 |
| ce_proto         | all_k10      | 0.565 ± 0.008 |
| ce_proto         | all_k15      | 0.577 ± 0.008 |
| ce_proto         | all_k3       | 0.503 ± 0.008 |
| ce_proto         | all_k5       | 0.534 ± 0.006 |
| finetune_full    | 5way_k1      | 0.680 ± 0.024 |
| finetune_full    | 5way_k10     | 0.844 ± 0.012 |
| finetune_full    | 5way_k15     | 0.873 ± 0.012 |
| finetune_full    | 5way_k3      | 0.781 ± 0.017 |
| finetune_full    | 5way_k5      | 0.806 ± 0.013 |
| protonet_mlp     | 5way_k1      | 0.644 ± 0.008 |
| protonet_mlp     | 5way_k10     | 0.815 ± 0.008 |
| protonet_mlp     | 5way_k10_w46 | 0.683 ± 0.006 |
| protonet_mlp     | 5way_k15     | 0.824 ± 0.006 |
| protonet_mlp     | 5way_k15_w46 | 0.691 ± 0.007 |
| protonet_mlp     | 5way_k1_w46  | 0.545 ± 0.006 |
| protonet_mlp     | 5way_k3      | 0.759 ± 0.005 |
| protonet_mlp     | 5way_k3_w46  | 0.640 ± 0.006 |
| protonet_mlp     | 5way_k5      | 0.788 ± 0.007 |
| protonet_mlp     | 5way_k5_w46  | 0.665 ± 0.008 |
| protonet_mlp     | all_k1       | 0.351 ± 0.010 |
| protonet_mlp     | all_k10      | 0.544 ± 0.008 |
| protonet_mlp     | all_k15      | 0.560 ± 0.008 |
| protonet_mlp     | all_k3       | 0.472 ± 0.005 |
| protonet_mlp     | all_k5       | 0.510 ± 0.008 |
| protonet_raw     | 5way_k1      | 0.370 ± 0.004 |
| protonet_raw     | 5way_k10     | 0.585 ± 0.001 |
| protonet_raw     | 5way_k10_w46 | 0.520 ± 0.004 |
| protonet_raw     | 5way_k15     | 0.605 ± 0.002 |
| protonet_raw     | 5way_k15_w46 | 0.538 ± 0.005 |
| protonet_raw     | 5way_k1_w46  | 0.335 ± 0.003 |
| protonet_raw     | 5way_k3      | 0.488 ± 0.004 |
| protonet_raw     | 5way_k3_w46  | 0.442 ± 0.004 |
| protonet_raw     | 5way_k5      | 0.533 ± 0.004 |
| protonet_raw     | 5way_k5_w46  | 0.477 ± 0.004 |
| protonet_raw     | all_k1       | 0.188 ± 0.004 |
| protonet_raw     | all_k10      | 0.343 ± 0.002 |
| protonet_raw     | all_k15      | 0.362 ± 0.003 |
| protonet_raw     | all_k3       | 0.274 ± 0.004 |
| protonet_raw     | all_k5       | 0.304 ± 0.004 |
| random_proto     | 5way_k1      | 0.375 ± 0.007 |
| random_proto     | 5way_k10     | 0.530 ± 0.010 |
| random_proto     | 5way_k10_w46 | 0.472 ± 0.007 |
| random_proto     | 5way_k15     | 0.546 ± 0.009 |
| random_proto     | 5way_k15_w46 | 0.485 ± 0.010 |
| random_proto     | 5way_k1_w46  | 0.344 ± 0.006 |
| random_proto     | 5way_k3      | 0.463 ± 0.007 |
| random_proto     | 5way_k3_w46  | 0.417 ± 0.007 |
| random_proto     | 5way_k5      | 0.493 ± 0.008 |
| random_proto     | 5way_k5_w46  | 0.442 ± 0.010 |
| random_proto     | all_k1       | 0.187 ± 0.003 |
| random_proto     | all_k10      | 0.258 ± 0.011 |
| random_proto     | all_k15      | 0.266 ± 0.012 |
| random_proto     | all_k3       | 0.226 ± 0.006 |
| random_proto     | all_k5       | 0.242 ± 0.010 |
| supervised_upper | all_full     | 0.782 ± 0.005 |
| triplet_proto    | 5way_k1      | 0.414 ± 0.010 |
| triplet_proto    | 5way_k10     | 0.700 ± 0.005 |
| triplet_proto    | 5way_k10_w46 | 0.601 ± 0.008 |
| triplet_proto    | 5way_k15     | 0.729 ± 0.006 |
| triplet_proto    | 5way_k15_w46 | 0.624 ± 0.007 |
| triplet_proto    | 5way_k1_w46  | 0.374 ± 0.007 |
| triplet_proto    | 5way_k3      | 0.574 ± 0.011 |
| triplet_proto    | 5way_k3_w46  | 0.500 ± 0.008 |
| triplet_proto    | 5way_k5      | 0.633 ± 0.008 |
| triplet_proto    | 5way_k5_w46  | 0.544 ± 0.010 |
| triplet_proto    | all_k1       | 0.227 ± 0.009 |
| triplet_proto    | all_k10      | 0.464 ± 0.007 |
| triplet_proto    | all_k15      | 0.494 ± 0.007 |
| triplet_proto    | all_k3       | 0.347 ± 0.007 |
| triplet_proto    | all_k5       | 0.401 ± 0.008 |

## X3: open-set rejection

| method         | setting      | aupr          | auroc         | fpr95         | openset_f1    |
|:---------------|:-------------|:--------------|:--------------|:--------------|:--------------|
| adaptquic_gate | indist_u30   | 0.458 ± 0.006 | 0.698 ± 0.005 | 0.873 ± 0.011 | nan           |
| adaptquic_gate | temporal_u30 | 0.337 ± 0.007 | 0.566 ± 0.010 | 0.945 ± 0.003 | nan           |
| gate_off       | indist_u30   | nan           | nan           | nan           | 0.607 ± 0.006 |
| gate_off       | temporal_u30 | nan           | nan           | nan           | 0.515 ± 0.005 |
| gate_on        | indist_u30   | nan           | nan           | nan           | 0.617 ± 0.007 |
| gate_on        | temporal_u30 | nan           | nan           | nan           | 0.521 ± 0.005 |
| knn_dist_ce    | indist_u30   | 0.472 ± 0.010 | 0.714 ± 0.013 | 0.862 ± 0.013 | nan           |
| knn_dist_ce    | temporal_u30 | 0.403 ± 0.009 | 0.631 ± 0.007 | 0.884 ± 0.011 | nan           |
| msp            | indist_u30   | 0.461 ± 0.011 | 0.709 ± 0.006 | 0.874 ± 0.013 | nan           |
| msp            | temporal_u30 | 0.353 ± 0.009 | 0.576 ± 0.005 | 0.927 ± 0.013 | nan           |

## X4: drift detection and recovery

| method              | setting         | bwt            | detect_delay_flows   | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total       | n_updates     |
|:--------------------|:----------------|:---------------|:---------------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:-------------------|:--------------|
| adaptquic           | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.728 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.591 ± 0.005 | 0.665 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 10.000 ± 31.623    | 0.000 ± 0.000 |
| adaptquic           | stream_injected | -0.010 ± 0.004 | nan                  | 0.000 ± 0.000 | 0.718 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.436 ± 0.021 | 0.658 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1620.000 ± 889.194 | 1.300 ± 0.483 |
| adwin_only          | stream          | -0.005 ± 0.006 | 4150.000 ± 1510.151  | 1.000 ± 0.000 | 0.723 ± 0.006  | 0.728 ± 0.007   | 0.677 ± 0.005 | 0.592 ± 0.004 | 0.666 ± 0.006 | 0.000 ± 0.000 | 0.323 ± 0.263 | 0.019 ± 0.016 | 9200.000 ± 163.299 | 2.000 ± 0.816 |
| adwin_only          | stream_injected | -0.009 ± 0.003 | 4150.000 ± 1510.151  | 1.000 ± 0.000 | 0.719 ± 0.005  | 0.728 ± 0.007   | 0.677 ± 0.005 | 0.431 ± 0.020 | 0.664 ± 0.006 | 0.000 ± 0.000 | 0.556 ± 0.000 | 0.038 ± 0.000 | 9440.000 ± 84.327  | 3.200 ± 0.422 |
| mmd_only            | stream          | -0.000 ± 0.001 | 9500.000             | 0.100 ± 0.316 | 0.728 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.591 ± 0.005 | 0.665 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 20.000 ± 63.246    | 0.100 ± 0.316 |
| mmd_only            | stream_injected | -0.019 ± 0.015 | 9500.000             | 0.100 ± 0.316 | 0.709 ± 0.018  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.465 ± 0.024 | 0.651 ± 0.013 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 940.000 ± 1299.744 | 4.700 ± 6.499 |
| periodic_retrain    | stream          | nan            | nan                  | nan           | nan            | nan             | 0.696 ± 0.005 | 0.638 ± 0.004 | 0.693 ± 0.002 | nan           | nan           | nan           | 39886.000 ± 0.000  | nan           |
| random_query_replay | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.728 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.591 ± 0.005 | 0.665 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 10.000 ± 31.623    | 0.000 ± 0.000 |
| static              | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.728 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.591 ± 0.005 | 0.665 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000      | 0.000 ± 0.000 |
| static              | stream_injected | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.728 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.323 ± 0.022 | 0.665 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000      | 0.000 ± 0.000 |

## X5: QUIC-version shift (both groups scored on the same classes)

| method    | setting                 | macro_f1      | n_classes      |
|:----------|:------------------------|:--------------|:---------------|
| adaptquic | b44_test|main_version   | 0.750 ± 0.008 | 22.000 ± 0.000 |
| adaptquic | b44_test|other_versions | 0.258 ± 0.037 | 22.000 ± 0.000 |
| adaptquic | b45_eval|main_version   | 0.687 ± 0.005 | 23.000 ± 0.000 |
| adaptquic | b45_eval|other_versions | 0.271 ± 0.033 | 23.000 ± 0.000 |
| adaptquic | b46_eval|main_version   | 0.622 ± 0.004 | 31.000 ± 0.000 |
| adaptquic | b46_eval|other_versions | 0.335 ± 0.032 | 31.000 ± 0.000 |
| adaptquic | b47_eval|main_version   | 0.642 ± 0.004 | 26.000 ± 0.000 |
| adaptquic | b47_eval|other_versions | 0.322 ± 0.022 | 26.000 ± 0.000 |
| rf        | b44_test|main_version   | 0.716 ± 0.002 | 22.000 ± 0.000 |
| rf        | b44_test|other_versions | 0.259 ± 0.021 | 22.000 ± 0.000 |
| rf        | b45_eval|main_version   | 0.621 ± 0.003 | 23.000 ± 0.000 |
| rf        | b45_eval|other_versions | 0.192 ± 0.018 | 23.000 ± 0.000 |
| rf        | b46_eval|main_version   | 0.555 ± 0.001 | 31.000 ± 0.000 |
| rf        | b46_eval|other_versions | 0.192 ± 0.031 | 31.000 ± 0.000 |
| rf        | b47_eval|main_version   | 0.577 ± 0.002 | 26.000 ± 0.000 |
| rf        | b47_eval|other_versions | 0.173 ± 0.020 | 26.000 ± 0.000 |

## X6: CPU latency (1 thread)

| method   | setting            |   decide_median_ms |   embed_median_ms |   median_ms |      ms |   p95_ms |   p99_ms |   pre_median_ms |   process_rss_mb |   size_mb |   throughput_fps |
|:---------|:-------------------|-------------------:|------------------:|------------:|--------:|---------:|---------:|----------------:|-----------------:|----------:|-----------------:|
| eager    | batch256           |            nan     |           nan     |     nan     | nan     |  nan     |  nan     |         nan     |           nan    |   nan     |         4308.49  |
| eager    | per_flow_b1        |              0.126 |             1.508 |       2.492 | nan     |    3.797 |    4.265 |           0.84  |           nan    |   nan     |          377.982 |
| jit      | per_flow_b1        |              0.133 |             1.053 |       2.039 | nan     |    2.997 |    3.532 |           0.843 |           nan    |   nan     |          462.732 |
| model    | size               |            nan     |           nan     |     nan     | nan     |  nan     |  nan     |         nan     |          1604.79 |     3.661 |          nan     |
| monitor  | per_flow_amortised |            nan     |           nan     |     nan     |   0.049 |  nan     |  nan     |         nan     |           nan    |   nan     |          nan     |

## Ablation A1

| method        | setting   | auroc_u30_dist   | auroc_u30_protomsp   | f1_5way_k5    | f1_all_k5     |
|:--------------|:----------|:-----------------|:---------------------|:--------------|:--------------|
| arcface       | fewshot   | 0.598 ± 0.016    | 0.699 ± 0.007        | 0.822 ± 0.005 | 0.546 ± 0.009 |
| cross_entropy | fewshot   | 0.724 ± 0.011    | 0.698 ± 0.003        | 0.812 ± 0.007 | 0.534 ± 0.007 |
| random_init   | fewshot   | 0.527 ± 0.010    | 0.543 ± 0.014        | 0.493 ± 0.008 | 0.241 ± 0.008 |
| triplet       | fewshot   | 0.577 ± 0.010    | 0.613 ± 0.007        | 0.636 ± 0.008 | 0.401 ± 0.008 |

## Ablation A2

| method     | setting   | bwt            | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit       | labels_query      | labels_total       | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:-----------|:----------|:---------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:-------------------|:------------------|:-------------------|:-------------------------|:--------------|:------------------|:---------------|
| adapt_full | stream    | -0.009 ± 0.004 | 0.000 ± 0.000 | 0.719 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.457 ± 0.023 | 0.661 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 910.000 ± 927.901  | 280.000 ± 103.280 | 1190.000 ± 990.454 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| adapt_last | stream    | -0.007 ± 0.002 | 0.000 ± 0.000 | 0.721 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.369 ± 0.024 | 0.658 ± 0.007 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2400.000 ± 601.849 | 280.000 ± 103.280 | 2680.000 ± 561.348 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| adapt_lora | stream    | -0.010 ± 0.005 | 0.000 ± 0.000 | 0.718 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.438 ± 0.022 | 0.658 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1290.000 ± 800.625 | 260.000 ± 96.609  | 1550.000 ± 761.942 | 0.000 ± 0.000            | 1.300 ± 0.483 | 800.000 ± 258.199 | 1.000 ± 0.000  |

## Ablation A5

| method        | setting   | bwt            | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit       | labels_query      | labels_total       | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:--------------|:----------|:---------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:-------------------|:------------------|:-------------------|:-------------------------|:--------------|:------------------|:---------------|
| query_entropy | M100      | -0.005 ± 0.004 | 0.000 ± 0.000 | 0.723 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.410 ± 0.025 | 0.662 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1800.000 ± 889.444 | 140.000 ± 51.640  | 1940.000 ± 892.188 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_entropy | M200      | -0.010 ± 0.005 | 0.000 ± 0.000 | 0.718 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.437 ± 0.021 | 0.658 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1320.000 ± 853.490 | 260.000 ± 96.609  | 1580.000 ± 823.003 | 0.000 ± 0.000            | 1.300 ± 0.483 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_entropy | M25       | -0.003 ± 0.005 | 0.000 ± 0.000 | 0.725 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.364 ± 0.019 | 0.663 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2510.000 ± 321.282 | 37.500 ± 17.678   | 2547.500 ± 325.630 | 0.000 ± 0.000            | 1.500 ± 0.707 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_entropy | M50       | -0.005 ± 0.005 | 0.000 ± 0.000 | 0.723 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.381 ± 0.028 | 0.663 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2400.000 ± 426.875 | 70.000 ± 25.820   | 2470.000 ± 423.740 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_random  | M100      | -0.004 ± 0.004 | 0.000 ± 0.000 | 0.724 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.396 ± 0.023 | 0.663 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2060.000 ± 658.618 | 140.000 ± 51.640  | 2200.000 ± 634.210 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_random  | M200      | -0.008 ± 0.004 | 0.000 ± 0.000 | 0.720 ± 0.009  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.424 ± 0.018 | 0.660 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1490.000 ± 943.339 | 280.000 ± 103.280 | 1770.000 ± 894.489 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_random  | M25       | -0.004 ± 0.003 | 0.000 ± 0.000 | 0.725 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.357 ± 0.023 | 0.663 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2500.000 ± 352.767 | 35.000 ± 12.910   | 2535.000 ± 356.137 | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| query_random  | M50       | -0.005 ± 0.005 | 0.000 ± 0.000 | 0.723 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.374 ± 0.025 | 0.663 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2250.000 ± 673.713 | 75.000 ± 35.355   | 2325.000 ± 665.102 | 0.000 ± 0.000            | 1.500 ± 0.707 | 800.000 ± 258.199 | 1.000 ± 0.000  |

## Ablation A6

| method     | setting    | bwt            | detected      | f1_5way_k5    | f1_server_perturbed   | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit        | labels_query      | labels_total        | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:-----------|:-----------|:---------------|:--------------|:--------------|:----------------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:------------------|:--------------------|:-------------------------|:--------------|:------------------|:---------------|
| jitter_off | robustness | nan            | nan           | 0.819 ± 0.005 | 0.722 ± 0.005         | nan            | nan             | 0.673 ± 0.003 | 0.594 ± 0.003 | 0.666 ± 0.005 | nan           | nan           | nan           | nan                 | nan               | nan                 | nan                      | nan           | nan               | nan            |
| jitter_on  | robustness | nan            | nan           | 0.823 ± 0.007 | 0.723 ± 0.006         | nan            | nan             | 0.671 ± 0.004 | 0.591 ± 0.005 | 0.665 ± 0.004 | nan           | nan           | nan           | nan                 | nan               | nan                 | nan                      | nan           | nan               | nan            |
| lora_r2    | stream     | -0.010 ± 0.005 | 0.000 ± 0.000 | nan           | nan                   | 0.718 ± 0.009  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.429 ± 0.018 | 0.657 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1740.000 ± 892.188  | 280.000 ± 103.280 | 2020.000 ± 868.971  | 0.000 ± 0.000            | 1.400 ± 0.516 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| lora_r4    | stream     | -0.010 ± 0.005 | 0.000 ± 0.000 | nan           | nan                   | 0.718 ± 0.008  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.438 ± 0.022 | 0.658 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1380.000 ± 934.285  | 260.000 ± 96.609  | 1640.000 ± 919.178  | 0.000 ± 0.000            | 1.300 ± 0.483 | 800.000 ± 258.199 | 1.000 ± 0.000  |
| lora_r8    | stream     | -0.008 ± 0.005 | 0.000 ± 0.000 | nan           | nan                   | 0.720 ± 0.007  | 0.728 ± 0.007   | 0.671 ± 0.004 | 0.440 ± 0.016 | 0.659 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1040.000 ± 1028.699 | 220.000 ± 63.246  | 1260.000 ± 1063.746 | 0.000 ± 0.000            | 1.100 ± 0.316 | 800.000 ± 258.199 | 1.000 ± 0.000  |

## Significance tests (paired over seeds, Holm-corrected within experiment)

| exp       | comparison                     | setting         | metric              |   n |   mean_diff |      ci_lo |      ci_hi |   cohen_d | test     |      p |   p_holm | significant_holm   |
|:----------|:-------------------------------|:----------------|:--------------------|----:|------------:|-----------:|-----------:|----------:|:---------|-------:|---------:|:-------------------|
| x1        | rf vs 0                        | gap             | f1_gap              |  10 |      0.0715 |     0.0704 |     0.0728 |   36.8455 | paired t | 0      |   0      | True               |
| x1        | adaptquic vs 0                 | gap             | f1_gap              |  10 |      0.0481 |     0.0456 |     0.0507 |   10.4801 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | 5way_k1         | macro_f1            |  10 |      0.3289 |     0.3234 |     0.3338 |   37.0988 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k1         | macro_f1            |  10 |      0.0547 |     0.0499 |     0.059  |    6.6931 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | 5way_k1         | macro_f1            |  10 |      0.0112 |     0.0043 |     0.0188 |    0.8775 | paired t | 0.0216 |   0.2117 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k1         | macro_f1            |  10 |      0.2845 |     0.2768 |     0.2916 |   21.4227 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full     | 5way_k1         | macro_f1            |  10 |      0.0188 |     0.0064 |     0.0316 |    0.8812 | paired t | 0.0212 |   0.2117 | False              |
| x2        | adaptquic vs protonet_raw      | 5way_k3         | macro_f1            |  10 |      0.3095 |     0.3053 |     0.3134 |   46.2211 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k3         | macro_f1            |  10 |      0.0388 |     0.0339 |     0.0428 |    4.8349 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | 5way_k3         | macro_f1            |  10 |      0.0123 |     0.0052 |     0.0184 |    1.0826 | paired t | 0.0076 |   0.1138 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k3         | macro_f1            |  10 |      0.2236 |     0.2136 |     0.2318 |   14.2733 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full     | 5way_k3         | macro_f1            |  10 |      0.0167 |     0.0082 |     0.0252 |    1.1379 | paired t | 0.0058 |   0.098  | False              |
| x2        | adaptquic vs protonet_raw      | 5way_k5         | macro_f1            |  10 |      0.2868 |     0.2835 |     0.29   |   48.8251 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k5         | macro_f1            |  10 |      0.0311 |     0.0261 |     0.0359 |    3.5717 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | 5way_k5         | macro_f1            |  10 |      0.0062 |     0.0016 |     0.01   |    0.8488 | paired t | 0.025  |   0.2117 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k5         | macro_f1            |  10 |      0.1862 |     0.1809 |     0.1917 |   19.3696 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full     | 5way_k5         | macro_f1            |  10 |      0.014  |     0.0068 |     0.0213 |    1.1094 | paired t | 0.0066 |   0.1062 | False              |
| x2        | adaptquic vs protonet_raw      | 5way_k10        | macro_f1            |  10 |      0.2584 |     0.2562 |     0.2601 |   74.5392 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k10        | macro_f1            |  10 |      0.0287 |     0.0237 |     0.0337 |    3.165  | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto          | 5way_k10        | macro_f1            |  10 |      0.0072 |     0.0044 |     0.0109 |    1.2452 | Wilcoxon | 0.002  |   0.0352 | True               |
| x2        | adaptquic vs triplet_proto     | 5way_k10        | macro_f1            |  10 |      0.1439 |     0.1393 |     0.1479 |   18.8577 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full     | 5way_k10        | macro_f1            |  10 |     -0.0006 |    -0.0089 |     0.0074 |   -0.0405 | paired t | 0.901  |   0.901  | False              |
| x2        | adaptquic vs protonet_raw      | 5way_k15        | macro_f1            |  10 |      0.245  |     0.241  |     0.2485 |   38.5521 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k15        | macro_f1            |  10 |      0.0265 |     0.022  |     0.0305 |    3.4009 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto          | 5way_k15        | macro_f1            |  10 |      0.0058 |     0.0014 |     0.0108 |    0.6993 | paired t | 0.0543 |   0.3259 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k15        | macro_f1            |  10 |      0.1215 |     0.116  |     0.1269 |   12.277  | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full     | 5way_k15        | macro_f1            |  10 |     -0.0225 |    -0.0314 |    -0.0136 |   -1.4796 | paired t | 0.0012 |   0.0231 | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k1_w46     | macro_f1            |  10 |      0.05   |     0.0422 |     0.0588 |    3.6017 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | 5way_k1_w46     | macro_f1            |  10 |      0.0123 |     0.0008 |     0.0235 |    0.6486 | paired t | 0.0705 |   0.3345 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k1_w46     | macro_f1            |  10 |      0.2215 |     0.2131 |     0.2291 |   17.0864 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k3_w46     | macro_f1            |  10 |      0.0256 |     0.0184 |     0.0323 |    2.1689 | paired t | 0.0001 |   0.0018 | True               |
| x2        | adaptquic vs ce_proto          | 5way_k3_w46     | macro_f1            |  10 |     -0.0053 |    -0.0149 |     0.0045 |   -0.3315 | paired t | 0.3219 |   0.6438 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k3_w46     | macro_f1            |  10 |      0.1655 |     0.1585 |     0.1714 |   15.2679 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k5_w46     | macro_f1            |  10 |      0.02   |     0.0118 |     0.0281 |    1.4642 | paired t | 0.0012 |   0.0235 | True               |
| x2        | adaptquic vs ce_proto          | 5way_k5_w46     | macro_f1            |  10 |     -0.0118 |    -0.0208 |    -0.0037 |   -0.8451 | paired t | 0.0255 |   0.2117 | False              |
| x2        | adaptquic vs triplet_proto     | 5way_k5_w46     | macro_f1            |  10 |      0.141  |     0.1338 |     0.1477 |   11.9034 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k10_w46    | macro_f1            |  10 |      0.0162 |     0.0106 |     0.0225 |    1.6516 | paired t | 0.0005 |   0.0115 | True               |
| x2        | adaptquic vs ce_proto          | 5way_k10_w46    | macro_f1            |  10 |     -0.0224 |    -0.0292 |    -0.016  |   -1.9976 | paired t | 0.0001 |   0.003  | True               |
| x2        | adaptquic vs triplet_proto     | 5way_k10_w46    | macro_f1            |  10 |      0.0985 |     0.0909 |     0.1058 |    7.7257 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp      | 5way_k15_w46    | macro_f1            |  10 |      0.0128 |     0.0058 |     0.0202 |    1.0515 | paired t | 0.0089 |   0.1241 | False              |
| x2        | adaptquic vs ce_proto          | 5way_k15_w46    | macro_f1            |  10 |     -0.0225 |    -0.0296 |    -0.016  |   -2.0165 | paired t | 0.0001 |   0.003  | True               |
| x2        | adaptquic vs triplet_proto     | 5way_k15_w46    | macro_f1            |  10 |      0.0806 |     0.0743 |     0.0867 |    7.5285 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | all_k1          | macro_f1            |  10 |      0.2186 |     0.213  |     0.2249 |   21.3278 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | all_k1          | macro_f1            |  10 |      0.0064 |    -0.0018 |     0.0138 |    0.4499 | paired t | 0.1885 |   0.5656 | False              |
| x2        | adaptquic vs triplet_proto     | all_k1          | macro_f1            |  10 |      0.1798 |     0.1708 |     0.188  |   11.8044 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | all_k3          | macro_f1            |  10 |      0.238  |     0.2311 |     0.2445 |   20.5162 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | all_k3          | macro_f1            |  10 |      0.0089 |     0.0002 |     0.0165 |    0.6588 | paired t | 0.0669 |   0.3345 | False              |
| x2        | adaptquic vs triplet_proto     | all_k3          | macro_f1            |  10 |      0.1649 |     0.157  |     0.1721 |   12.8214 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | all_k5          | macro_f1            |  10 |      0.2419 |     0.2349 |     0.2481 |   21.3913 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | all_k5          | macro_f1            |  10 |      0.012  |     0.0044 |     0.0183 |    0.998  | paired t | 0.0116 |   0.1511 | False              |
| x2        | adaptquic vs triplet_proto     | all_k5          | macro_f1            |  10 |      0.1453 |     0.1364 |     0.1535 |    9.9191 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | all_k10         | macro_f1            |  10 |      0.2347 |     0.2264 |     0.2422 |   17.291  | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | all_k10         | macro_f1            |  10 |      0.0131 |     0.0043 |     0.0212 |    0.902  | paired t | 0.019  |   0.2092 | False              |
| x2        | adaptquic vs triplet_proto     | all_k10         | macro_f1            |  10 |      0.1138 |     0.105  |     0.122  |    7.5792 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw      | all_k15         | macro_f1            |  10 |      0.2276 |     0.2197 |     0.2346 |   17.7021 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto          | all_k15         | macro_f1            |  10 |      0.0134 |     0.005  |     0.021  |    0.9759 | paired t | 0.013  |   0.1561 | False              |
| x2        | adaptquic vs triplet_proto     | all_k15         | macro_f1            |  10 |      0.0964 |     0.0869 |     0.1049 |    6.3488 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | indist_u10      | auroc               |  10 |     -0.0131 |    -0.0187 |    -0.0075 |   -1.2761 | paired t | 0.0029 |   0.0767 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u10      | auroc               |  10 |     -0.0179 |    -0.0264 |    -0.0095 |   -1.1906 | paired t | 0.0045 |   0.0935 | False              |
| x3        | adaptquic_gate vs msp          | indist_u20      | auroc               |  10 |     -0.014  |    -0.0204 |    -0.0078 |   -1.2346 | paired t | 0.0036 |   0.0899 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u20      | auroc               |  10 |     -0.018  |    -0.0273 |    -0.0087 |   -1.0931 | paired t | 0.0072 |   0.1224 | False              |
| x3        | adaptquic_gate vs msp          | indist_u30      | auroc               |  10 |     -0.0116 |    -0.0162 |    -0.0069 |   -1.3383 | paired t | 0.0022 |   0.0594 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u30      | auroc               |  10 |     -0.0167 |    -0.0242 |    -0.0093 |   -1.2312 | paired t | 0.0037 |   0.0899 | False              |
| x3        | adaptquic_gate vs msp          | indist_u40      | auroc               |  10 |     -0.0113 |    -0.0166 |    -0.0056 |   -1.1054 | paired t | 0.0068 |   0.1219 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u40      | auroc               |  10 |     -0.0155 |    -0.0226 |    -0.008  |   -1.19   | paired t | 0.0045 |   0.0935 | False              |
| x3        | adaptquic_gate vs msp          | indist_u50      | auroc               |  10 |     -0.0122 |    -0.0177 |    -0.0066 |   -1.1904 | paired t | 0.0045 |   0.0935 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u50      | auroc               |  10 |     -0.0172 |    -0.0255 |    -0.0097 |   -1.2116 | paired t | 0.004  |   0.0899 | False              |
| x3        | adaptquic_gate vs msp          | temporal_u10    | auroc               |  10 |     -0.0095 |    -0.0169 |    -0.0023 |   -0.7778 | paired t | 0.0362 |   0.4766 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u10    | auroc               |  10 |     -0.0628 |    -0.0723 |    -0.0543 |   -3.9827 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u20    | auroc               |  10 |     -0.01   |    -0.0174 |    -0.0026 |   -0.8028 | paired t | 0.0318 |   0.4766 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u20    | auroc               |  10 |     -0.0645 |    -0.0733 |    -0.0559 |   -4.356  | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u30    | auroc               |  10 |     -0.0104 |    -0.0181 |    -0.0026 |   -0.7986 | paired t | 0.0325 |   0.4766 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u30    | auroc               |  10 |     -0.0647 |    -0.0727 |    -0.0566 |   -4.6661 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u40    | auroc               |  10 |     -0.0103 |    -0.0182 |    -0.0025 |   -0.7895 | paired t | 0.0341 |   0.4766 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u40    | auroc               |  10 |     -0.0656 |    -0.0738 |    -0.0573 |   -4.6724 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u50    | auroc               |  10 |     -0.0104 |    -0.0182 |    -0.0027 |   -0.7867 | paired t | 0.0345 |   0.4766 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u50    | auroc               |  10 |     -0.0648 |    -0.0735 |    -0.056  |   -4.2282 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | indist_u10      | fpr95               |  10 |     -0.0032 |    -0.0157 |     0.0103 |   -0.1395 | paired t | 0.6695 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u10      | fpr95               |  10 |      0.0112 |    -0.0051 |     0.0268 |    0.3959 | paired t | 0.2422 |   1      | False              |
| x3        | adaptquic_gate vs msp          | indist_u20      | fpr95               |  10 |      0.0026 |    -0.0106 |     0.016  |    0.1124 | paired t | 0.7304 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u20      | fpr95               |  10 |      0.0164 |     0.0035 |     0.0295 |    0.7362 | paired t | 0.0449 |   0.4766 | False              |
| x3        | adaptquic_gate vs msp          | indist_u30      | fpr95               |  10 |     -0.0013 |    -0.012  |     0.0099 |   -0.0695 | paired t | 0.8309 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u30      | fpr95               |  10 |      0.011  |    -0.0016 |     0.0241 |    0.5053 | paired t | 0.1445 |   1      | False              |
| x3        | adaptquic_gate vs msp          | indist_u40      | fpr95               |  10 |     -0.0013 |    -0.0109 |     0.0085 |   -0.0768 | paired t | 0.8136 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u40      | fpr95               |  10 |      0.0107 |    -0.0007 |     0.0225 |    0.5253 | paired t | 0.131  |   1      | False              |
| x3        | adaptquic_gate vs msp          | indist_u50      | fpr95               |  10 |      0.0001 |    -0.0104 |     0.0112 |    0.0054 | paired t | 0.9867 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | indist_u50      | fpr95               |  10 |      0.0127 |     0.0019 |     0.0238 |    0.6894 | paired t | 0.0572 |   0.5145 | False              |
| x3        | adaptquic_gate vs msp          | temporal_u10    | fpr95               |  10 |      0.0206 |     0.0109 |     0.0301 |    1.2248 | paired t | 0.0038 |   0.0899 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u10    | fpr95               |  10 |      0.0601 |     0.0514 |     0.0699 |    3.934  | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u20    | fpr95               |  10 |      0.0177 |     0.0106 |     0.0253 |    1.3815 | paired t | 0.0018 |   0.054  | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u20    | fpr95               |  10 |      0.0599 |     0.052  |     0.069  |    4.0963 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u30    | fpr95               |  10 |      0.0187 |     0.0109 |     0.0264 |    1.3757 | paired t | 0.0018 |   0.054  | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u30    | fpr95               |  10 |      0.0612 |     0.0548 |     0.0683 |    5.3305 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u40    | fpr95               |  10 |      0.0211 |     0.0125 |     0.0303 |    1.3559 | paired t | 0.002  |   0.0568 | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u40    | fpr95               |  10 |      0.0634 |     0.0552 |     0.0724 |    4.2107 | paired t | 0      |   0      | True               |
| x3        | adaptquic_gate vs msp          | temporal_u50    | fpr95               |  10 |      0.016  |     0.0069 |     0.0257 |    0.9799 | paired t | 0.0128 |   0.204  | False              |
| x3        | adaptquic_gate vs knn_dist_ce  | temporal_u50    | fpr95               |  10 |      0.0588 |     0.0509 |     0.0671 |    4.0948 | paired t | 0      |   0      | True               |
| x4        | adaptquic vs mmd_only          | stream          | f1_w45              |  10 |     -0      |    -0      |     0      |   -0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only        | stream          | f1_w45              |  10 |     -0.0055 |    -0.0067 |    -0.0042 |   -2.4638 | Wilcoxon | 0.002  |   0.0234 | True               |
| x4        | adaptquic vs mmd_only          | stream          | f1_w46              |  10 |      0.0002 |     0      |     0.0007 |    0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only        | stream          | f1_w46              |  10 |     -0.001  |    -0.0031 |     0.0011 |   -0.2655 | paired t | 0.4228 |   1      | False              |
| x4        | adaptquic vs mmd_only          | stream          | f1_w47              |  10 |     -0      |    -0      |     0      |   -0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only        | stream          | f1_w47              |  10 |     -0.0013 |    -0.0035 |     0.0011 |   -0.3082 | paired t | 0.3552 |   1      | False              |
| x4        | adaptquic vs mmd_only          | stream          | f1_w44_after        |  10 |      0.0002 |     0      |     0.0006 |    0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only        | stream          | f1_w44_after        |  10 |      0.0052 |     0.0021 |     0.0091 |    0.8546 | paired t | 0.0243 |   0.2186 | False              |
| x4        | adaptquic vs static            | stream          | labels_total        |  10 |     10      |     0      |    30      |    0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only          | stream          | labels_total        |  10 |    -10      |   -30      |     0      |   -0.3162 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only        | stream          | labels_total        |  10 |  -9190      | -9310      | -9100      |  -55.2506 | Wilcoxon | 0.002  |   0.0234 | True               |
| x4        | adaptquic vs adwin_only        | stream          | far_stable          |  10 |     -0.0192 |    -0.0308 |    -0.0115 |   -1.2247 | Wilcoxon | 0.0078 |   0.0781 | False              |
| x4        | adaptquic vs static            | stream_injected | f1_w46              |  10 |      0.1132 |     0.1035 |     0.1235 |    6.7509 | paired t | 0      |   0      | True               |
| a1        | arcface vs cross_entropy       | fewshot         | f1_5way_k5          |  10 |      0.0093 |     0.0046 |     0.0135 |    1.1724 | paired t | 0.0049 |   0.0195 | True               |
| a1        | arcface vs triplet             | fewshot         | f1_5way_k5          |  10 |      0.1861 |     0.1797 |     0.1923 |   16.6165 | paired t | 0      |   0      | True               |
| a1        | arcface vs random_init         | fewshot         | f1_5way_k5          |  10 |      0.3284 |     0.323  |     0.3333 |   36.8288 | paired t | 0      |   0      | True               |
| a1        | arcface vs cross_entropy       | fewshot         | f1_all_k5           |  10 |      0.0115 |     0.0038 |     0.0185 |    0.9391 | paired t | 0.0157 |   0.0354 | True               |
| a1        | arcface vs triplet             | fewshot         | f1_all_k5           |  10 |      0.1451 |     0.1381 |     0.1518 |   12.4431 | paired t | 0      |   0      | True               |
| a1        | arcface vs random_init         | fewshot         | f1_all_k5           |  10 |      0.3044 |     0.2956 |     0.3119 |   22.1408 | paired t | 0      |   0      | True               |
| a1        | arcface vs cross_entropy       | fewshot         | auroc_u30_dist      |  10 |     -0.1259 |    -0.1359 |    -0.1151 |   -7.0078 | paired t | 0      |   0      | True               |
| a1        | arcface vs triplet             | fewshot         | auroc_u30_dist      |  10 |      0.0216 |     0.0086 |     0.0341 |    0.9953 | paired t | 0.0118 |   0.0354 | True               |
| a1        | arcface vs random_init         | fewshot         | auroc_u30_dist      |  10 |      0.0712 |     0.0615 |     0.0822 |    3.7725 | Wilcoxon | 0.002  |   0.0098 | True               |
| a1        | arcface vs cross_entropy       | fewshot         | auroc_u30_protomsp  |  10 |      0.0008 |    -0.0042 |     0.0061 |    0.0919 | paired t | 0.7779 |   0.7779 | False              |
| a1        | arcface vs triplet             | fewshot         | auroc_u30_protomsp  |  10 |      0.086  |     0.08   |     0.0924 |    7.8868 | paired t | 0      |   0      | True               |
| a1        | arcface vs random_init         | fewshot         | auroc_u30_protomsp  |  10 |      0.156  |     0.148  |     0.1655 |   10.3552 | paired t | 0      |   0      | True               |
| a2        | adapt_lora vs adapt_full       | stream          | f1_w46              |  10 |     -0.0188 |    -0.0312 |    -0.0069 |   -0.908  | paired t | 0.0184 |   0.0737 | False              |
| a2        | adapt_lora vs adapt_last       | stream          | f1_w46              |  10 |      0.069  |     0.062  |     0.0767 |    5.6878 | paired t | 0      |   0      | True               |
| a2        | adapt_lora vs adapt_full       | stream          | f1_w47              |  10 |     -0.0037 |    -0.0057 |    -0.0019 |   -1.0653 | Wilcoxon | 0.0039 |   0.0195 | True               |
| a2        | adapt_lora vs adapt_last       | stream          | f1_w47              |  10 |     -0.0003 |    -0.0035 |     0.002  |   -0.0633 | Wilcoxon | 0.625  |   0.9843 | False              |
| a2        | adapt_lora vs adapt_full       | stream          | bwt                 |  10 |     -0.0012 |    -0.0041 |     0.002  |   -0.2264 | paired t | 0.4922 |   0.9843 | False              |
| a2        | adapt_lora vs adapt_last       | stream          | bwt                 |  10 |     -0.0025 |    -0.0052 |    -0.0001 |   -0.5369 | paired t | 0.1238 |   0.3714 | False              |
| a5        | query_entropy vs query_random  | M25             | f1_w46              |  10 |      0.0077 |     0.0008 |     0.0151 |    0.5874 | paired t | 0.0962 |   0.481  | False              |
| a5        | query_entropy vs query_random  | M25             | f1_w47              |  10 |      0      |    -0.0017 |     0.0017 |    0.0081 | paired t | 0.9801 |   0.9801 | False              |
| a5        | query_entropy vs query_random  | M50             | f1_w46              |  10 |      0.0063 |    -0.0059 |     0.0208 |    0.2704 | paired t | 0.4147 |   0.8294 | False              |
| a5        | query_entropy vs query_random  | M50             | f1_w47              |  10 |     -0.0007 |    -0.0014 |    -0.0001 |   -0.6296 | paired t | 0.0777 |   0.4662 | False              |
| a5        | query_entropy vs query_random  | M100            | f1_w46              |  10 |      0.0142 |     0.0085 |     0.0199 |    1.4263 | paired t | 0.0015 |   0.0117 | True               |
| a5        | query_entropy vs query_random  | M100            | f1_w47              |  10 |     -0.0007 |    -0.0017 |     0.0003 |   -0.4148 | paired t | 0.2221 |   0.6664 | False              |
| a5        | query_entropy vs query_random  | M200            | f1_w46              |  10 |      0.0131 |     0.0028 |     0.0218 |    0.805  | Wilcoxon | 0.0273 |   0.1914 | False              |
| a5        | query_entropy vs query_random  | M200            | f1_w47              |  10 |     -0.0022 |    -0.0046 |    -0      |   -0.5644 | paired t | 0.108  |   0.481  | False              |
| a6        | jitter_on vs jitter_off        | robustness      | f1_w45              |  10 |     -0.0019 |    -0.0042 |     0.0004 |   -0.4744 | paired t | 0.1678 |   0.6713 | False              |
| a6        | jitter_on vs jitter_off        | robustness      | f1_w46              |  10 |     -0.0022 |    -0.0046 |    -0.0001 |   -0.5503 | paired t | 0.1158 |   0.579  | False              |
| a6        | jitter_on vs jitter_off        | robustness      | f1_w47              |  10 |     -0.0014 |    -0.0038 |     0.0011 |   -0.3461 | paired t | 0.3022 |   0.6713 | False              |
| a6        | jitter_on vs jitter_off        | robustness      | f1_server_perturbed |  10 |      0.0012 |    -0.0009 |     0.0036 |    0.3126 | paired t | 0.3488 |   0.6713 | False              |
| a6        | jitter_on vs jitter_off        | robustness      | f1_5way_k5          |  10 |      0.0044 |    -0.0015 |     0.0094 |    0.4711 | paired t | 0.1705 |   0.6713 | False              |
| baselines | adaptquic_proto vs rf          | b44_test        | macro_f1            |  10 |      0.052  |     0.0477 |     0.0558 |    7.4333 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs rf_raw      | b44_test        | macro_f1            |  10 |     -0.0363 |    -0.0404 |    -0.0326 |   -5.4373 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs hgb         | b44_test        | macro_f1            |  10 |      0.0444 |     0.0383 |     0.0506 |    4.0056 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp         | b44_test        | macro_f1            |  10 |      0.0516 |     0.0481 |     0.055  |    8.3316 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9    | b44_test        | macro_f1            |  10 |      0.2022 |     0.1973 |     0.2074 |   21.6473 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce   | b44_test        | macro_f1            |  10 |     -0.0252 |    -0.03   |    -0.0204 |   -2.82   | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs arcface_knn | b44_test        | macro_f1            |  10 |     -0.0011 |    -0.0035 |     0.0014 |   -0.2619 | paired t | 0.429  |   0.5902 | False              |
| baselines | adaptquic_proto vs rf          | b45_eval        | macro_f1            |  10 |      0.079  |     0.0765 |     0.0819 |   16.3714 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs rf_raw      | b45_eval        | macro_f1            |  10 |     -0.0133 |    -0.0156 |    -0.0103 |   -2.8644 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs hgb         | b45_eval        | macro_f1            |  10 |      0.0514 |     0.0463 |     0.0571 |    5.3417 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp         | b45_eval        | macro_f1            |  10 |      0.0563 |     0.0533 |     0.0598 |    9.5966 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9    | b45_eval        | macro_f1            |  10 |      0.2052 |     0.2022 |     0.2084 |   37.6635 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce   | b45_eval        | macro_f1            |  10 |     -0.0187 |    -0.0225 |    -0.0144 |   -2.6553 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs arcface_knn | b45_eval        | macro_f1            |  10 |      0.0075 |     0.0055 |     0.0096 |    2.1017 | paired t | 0.0001 |   0.0006 | True               |
| baselines | adaptquic_proto vs rf          | b46_eval        | macro_f1            |  10 |      0.0636 |     0.0608 |     0.0665 |   12.6417 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs rf_raw      | b46_eval        | macro_f1            |  10 |     -0.002  |    -0.005  |     0.0014 |   -0.3515 | paired t | 0.2951 |   0.5902 | False              |
| baselines | adaptquic_proto vs hgb         | b46_eval        | macro_f1            |  10 |      0.064  |     0.0601 |     0.0681 |    8.7557 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp         | b46_eval        | macro_f1            |  10 |      0.0503 |     0.0459 |     0.0549 |    6.3556 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9    | b46_eval        | macro_f1            |  10 |      0.1662 |     0.1611 |     0.1712 |   18.3337 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce   | b46_eval        | macro_f1            |  10 |     -0.0151 |    -0.0187 |    -0.0117 |   -2.4078 | paired t | 0      |   0.0002 | True               |
| baselines | adaptquic_proto vs arcface_knn | b46_eval        | macro_f1            |  10 |      0.0046 |     0.0031 |     0.0063 |    1.6797 | paired t | 0.0005 |   0.0024 | True               |
| baselines | adaptquic_proto vs rf          | b47_eval        | macro_f1            |  10 |      0.0834 |     0.0811 |     0.0859 |   19.9902 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs rf_raw      | b47_eval        | macro_f1            |  10 |     -0.0034 |    -0.0059 |    -0.0004 |   -0.7307 | paired t | 0.0462 |   0.1386 | False              |
| baselines | adaptquic_proto vs hgb         | b47_eval        | macro_f1            |  10 |      0.0704 |     0.0661 |     0.075  |    8.9812 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp         | b47_eval        | macro_f1            |  10 |      0.0575 |     0.0544 |     0.0606 |    9.9653 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9    | b47_eval        | macro_f1            |  10 |      0.2056 |     0.2007 |     0.2115 |   21.9232 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce   | b47_eval        | macro_f1            |  10 |     -0.0183 |    -0.0224 |    -0.0143 |   -2.4893 | paired t | 0      |   0.0002 | True               |
| baselines | adaptquic_proto vs arcface_knn | b47_eval        | macro_f1            |  10 |      0.0051 |     0.0034 |     0.007  |    1.5789 | Wilcoxon | 0.002  |   0.0078 | True               |
| a3        | gate_on vs gate_off            | indist_u10      | openset_f1          |  10 |      0.0063 |     0.0052 |     0.0071 |    4.0713 | Wilcoxon | 0.002  |   0.0039 | True               |
| a3        | gate_on vs gate_off            | indist_u30      | openset_f1          |  10 |      0.0101 |     0.009  |     0.0108 |    6.7784 | paired t | 0      |   0      | True               |
| a3        | gate_on vs gate_off            | indist_u50      | openset_f1          |  10 |      0.0122 |     0.0111 |     0.013  |    7.7913 | Wilcoxon | 0.002  |   0.0039 | True               |

## Phase 2 targets

| target                                                            | value                         | met   |
|:------------------------------------------------------------------|:------------------------------|:------|
| T1 few-shot within 5 pts of supervised upper bound (22-way, K=15) | 0.590 vs 0.782 (gap 19.2 pts) | False |
| T2a macro-F1 on W45 within 5 pts of W44 baseline after adaptation | 0.671 vs 0.728                | False |
| T2b false-alarm rate < 5% on stable weeks (and W44 control)       | stable 0.000 / control 0.000  | True  |
| T3 median per-flow latency <= 5 ms (1 CPU thread)                 | 2.49 ms (p95 3.80)            | True  |

## Comparison with existing research (not like-for-like; see caveats)

| paper                                   | reported                                                 | ours                                                   | caveat                                                     |
|:----------------------------------------|:---------------------------------------------------------|:-------------------------------------------------------|:-----------------------------------------------------------|
| E2 Universal Embedding (Luxemburk 2025) | 94.83% acc., unseen domains (SNI), 33.7M flows           | closed-set b44_test: acc 0.758, F1 0.728               | different task (domain recognition), data scale, class set |
| E4 Taming Volatility (Jozsa 2025)       | 95.2% macro-F1 (federated, 7 classes); 97.5% centralised | our MLP baseline, b44_test: F1 0.676                   | 7 service classes, 2 weeks, federated                      |
| E5 CL-MetaFlow (Li 2025)                | 0.620 macro-F1, 5-way 5-shot                             | AdaptQUIC 5-way 5-shot (novel QUIC services): F1 0.820 | VPN/Tor TCP data, not QUIC; different classes              |
| E9 Pettorru (2025)                      | 91.55% acc., compact CNN, 5 classes                      | our E9-style CNN, b44_test: acc 0.587                  | UC Davis QUIC, 5 Google services, random split             |
