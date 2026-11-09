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
| adaptquic_proto | b44_test  | 0.767 ± 0.006 | 0.762 ± 0.006 | 0.740 ± 0.008 |
| adaptquic_proto | b45_eval  | 0.682 ± 0.004 | 0.676 ± 0.004 | 0.681 ± 0.006 |
| adaptquic_proto | b46_eval  | 0.627 ± 0.006 | 0.620 ± 0.006 | 0.603 ± 0.006 |
| adaptquic_proto | b47_eval  | 0.682 ± 0.004 | 0.676 ± 0.004 | 0.675 ± 0.004 |
| arcface_knn_e2  | b44_test  | 0.773 ± 0.004 | 0.768 ± 0.004 | 0.740 ± 0.005 |
| arcface_knn_e2  | b45_eval  | 0.681 ± 0.003 | 0.675 ± 0.003 | 0.674 ± 0.004 |
| arcface_knn_e2  | b46_eval  | 0.630 ± 0.004 | 0.623 ± 0.004 | 0.594 ± 0.004 |
| arcface_knn_e2  | b47_eval  | 0.681 ± 0.004 | 0.675 ± 0.004 | 0.669 ± 0.005 |
| cnn1d_e9        | b44_test  | 0.585 ± 0.006 | 0.576 ± 0.006 | 0.526 ± 0.008 |
| cnn1d_e9        | b45_eval  | 0.491 ± 0.008 | 0.482 ± 0.008 | 0.468 ± 0.008 |
| cnn1d_e9        | b46_eval  | 0.463 ± 0.006 | 0.453 ± 0.006 | 0.427 ± 0.011 |
| cnn1d_e9        | b47_eval  | 0.490 ± 0.011 | 0.481 ± 0.012 | 0.462 ± 0.012 |
| mlp             | b44_test  | 0.716 ± 0.003 | 0.710 ± 0.003 | 0.675 ± 0.004 |
| mlp             | b45_eval  | 0.624 ± 0.003 | 0.617 ± 0.003 | 0.614 ± 0.002 |
| mlp             | b46_eval  | 0.577 ± 0.005 | 0.570 ± 0.005 | 0.539 ± 0.003 |
| mlp             | b47_eval  | 0.622 ± 0.004 | 0.615 ± 0.005 | 0.606 ± 0.005 |
| resnet_ce       | b44_test  | 0.796 ± 0.002 | 0.792 ± 0.003 | 0.756 ± 0.002 |
| resnet_ce       | b45_eval  | 0.701 ± 0.004 | 0.696 ± 0.004 | 0.687 ± 0.005 |
| resnet_ce       | b46_eval  | 0.651 ± 0.006 | 0.645 ± 0.006 | 0.608 ± 0.007 |
| resnet_ce       | b47_eval  | 0.698 ± 0.006 | 0.693 ± 0.006 | 0.681 ± 0.006 |
| rf              | b44_test  | 0.717 ± 0.001 | 0.711 ± 0.001 | 0.675 ± 0.003 |
| rf              | b45_eval  | 0.604 ± 0.000 | 0.596 ± 0.000 | 0.592 ± 0.001 |
| rf              | b46_eval  | 0.562 ± 0.001 | 0.554 ± 0.001 | 0.528 ± 0.001 |
| rf              | b47_eval  | 0.597 ± 0.001 | 0.589 ± 0.001 | 0.582 ± 0.001 |

## X1: random vs forward-chained split

| method    | setting      | f1_gap        | macro_f1      |
|:----------|:-------------|:--------------|:--------------|
| adaptquic | gap          | 0.049 ± 0.009 | nan           |
| adaptquic | random       | nan           | 0.703 ± 0.006 |
| adaptquic | temporal_w45 | nan           | 0.681 ± 0.006 |
| adaptquic | temporal_w46 | nan           | 0.603 ± 0.006 |
| adaptquic | temporal_w47 | nan           | 0.675 ± 0.004 |
| rf        | gap          | 0.072 ± 0.002 | nan           |
| rf        | random       | nan           | 0.639 ± 0.002 |
| rf        | temporal_w45 | nan           | 0.592 ± 0.001 |
| rf        | temporal_w46 | nan           | 0.528 ± 0.001 |
| rf        | temporal_w47 | nan           | 0.582 ± 0.001 |

## X2: few-shot macro-F1

| method                 | setting   | macro_f1      |
|:-----------------------|:----------|:--------------|
| adaptquic              | 5way_k1   | 0.689 ± 0.008 |
| adaptquic              | 5way_k10  | 0.842 ± 0.009 |
| adaptquic              | 5way_k15  | 0.851 ± 0.005 |
| adaptquic              | 5way_k3   | 0.792 ± 0.007 |
| adaptquic              | 5way_k5   | 0.821 ± 0.007 |
| adaptquic              | all_k1    | 0.394 ± 0.010 |
| adaptquic              | all_k10   | 0.574 ± 0.010 |
| adaptquic              | all_k15   | 0.590 ± 0.012 |
| adaptquic              | all_k3    | 0.512 ± 0.012 |
| adaptquic              | all_k5    | 0.541 ± 0.011 |
| ce_proto               | 5way_k1   | 0.685 ± 0.007 |
| ce_proto               | 5way_k10  | 0.833 ± 0.005 |
| ce_proto               | 5way_k15  | 0.844 ± 0.004 |
| ce_proto               | 5way_k3   | 0.779 ± 0.004 |
| ce_proto               | 5way_k5   | 0.811 ± 0.002 |
| ce_proto               | all_k1    | 0.402 ± 0.002 |
| ce_proto               | all_k10   | 0.562 ± 0.006 |
| ce_proto               | all_k15   | 0.572 ± 0.005 |
| ce_proto               | all_k3    | 0.501 ± 0.009 |
| ce_proto               | all_k5    | 0.527 ± 0.006 |
| finetune_full          | 5way_k1   | 0.666 ± 0.019 |
| finetune_full          | 5way_k10  | 0.852 ± 0.014 |
| finetune_full          | 5way_k15  | 0.867 ± 0.024 |
| finetune_full          | 5way_k3   | 0.773 ± 0.021 |
| finetune_full          | 5way_k5   | 0.827 ± 0.009 |
| protonet_mlp           | 5way_k1   | 0.636 ± 0.008 |
| protonet_mlp           | 5way_k10  | 0.813 ± 0.005 |
| protonet_mlp           | 5way_k15  | 0.822 ± 0.007 |
| protonet_mlp           | 5way_k3   | 0.761 ± 0.004 |
| protonet_mlp           | 5way_k5   | 0.790 ± 0.007 |
| protonet_mlp           | all_k1    | 0.354 ± 0.012 |
| protonet_mlp           | all_k10   | 0.541 ± 0.010 |
| protonet_mlp           | all_k15   | 0.555 ± 0.013 |
| protonet_mlp           | all_k3    | 0.474 ± 0.011 |
| protonet_mlp           | all_k5    | 0.505 ± 0.012 |
| protonet_raw           | 5way_k1   | 0.368 ± 0.003 |
| protonet_raw           | 5way_k10  | 0.589 ± 0.003 |
| protonet_raw           | 5way_k15  | 0.607 ± 0.006 |
| protonet_raw           | 5way_k3   | 0.488 ± 0.012 |
| protonet_raw           | 5way_k5   | 0.534 ± 0.006 |
| protonet_raw           | all_k1    | 0.190 ± 0.007 |
| protonet_raw           | all_k10   | 0.338 ± 0.007 |
| protonet_raw           | all_k15   | 0.361 ± 0.004 |
| protonet_raw           | all_k3    | 0.280 ± 0.005 |
| protonet_raw           | all_k5    | 0.305 ± 0.005 |
| random_proto           | 5way_k1   | 0.373 ± 0.009 |
| random_proto           | 5way_k10  | 0.529 ± 0.012 |
| random_proto           | 5way_k15  | 0.542 ± 0.011 |
| random_proto           | 5way_k3   | 0.462 ± 0.008 |
| random_proto           | 5way_k5   | 0.491 ± 0.009 |
| random_proto           | all_k1    | 0.192 ± 0.010 |
| random_proto           | all_k10   | 0.255 ± 0.010 |
| random_proto           | all_k15   | 0.262 ± 0.012 |
| random_proto           | all_k3    | 0.229 ± 0.009 |
| random_proto           | all_k5    | 0.243 ± 0.013 |
| supervised_upper       | all_full  | 0.763 ± 0.002 |
| triplet_proto_cdtf_stp | 5way_k1   | 0.413 ± 0.010 |
| triplet_proto_cdtf_stp | 5way_k10  | 0.699 ± 0.006 |
| triplet_proto_cdtf_stp | 5way_k15  | 0.729 ± 0.008 |
| triplet_proto_cdtf_stp | 5way_k3   | 0.575 ± 0.007 |
| triplet_proto_cdtf_stp | 5way_k5   | 0.633 ± 0.010 |
| triplet_proto_cdtf_stp | all_k1    | 0.220 ± 0.013 |
| triplet_proto_cdtf_stp | all_k10   | 0.463 ± 0.009 |
| triplet_proto_cdtf_stp | all_k15   | 0.493 ± 0.005 |
| triplet_proto_cdtf_stp | all_k3    | 0.347 ± 0.007 |
| triplet_proto_cdtf_stp | all_k5    | 0.397 ± 0.013 |

## X3: open-set rejection

| method         | setting      | aupr          | auroc         | fpr95         | openset_f1    |
|:---------------|:-------------|:--------------|:--------------|:--------------|:--------------|
| adaptquic_gate | indist_u30   | 0.387 ± 0.009 | 0.605 ± 0.014 | 0.903 ± 0.008 | nan           |
| adaptquic_gate | temporal_u30 | 0.404 ± 0.005 | 0.621 ± 0.009 | 0.886 ± 0.011 | nan           |
| gate_off       | indist_u30   | nan           | nan           | nan           | 0.618 ± 0.005 |
| gate_off       | temporal_u30 | nan           | nan           | nan           | 0.528 ± 0.005 |
| gate_on        | indist_u30   | nan           | nan           | nan           | 0.628 ± 0.007 |
| gate_on        | temporal_u30 | nan           | nan           | nan           | 0.536 ± 0.005 |
| knn_dist_ce    | indist_u30   | 0.482 ± 0.008 | 0.727 ± 0.005 | 0.857 ± 0.011 | nan           |
| knn_dist_ce    | temporal_u30 | 0.412 ± 0.005 | 0.635 ± 0.004 | 0.878 ± 0.002 | nan           |
| msp            | indist_u30   | 0.474 ± 0.007 | 0.715 ± 0.004 | 0.855 ± 0.013 | nan           |
| msp            | temporal_u30 | 0.353 ± 0.004 | 0.574 ± 0.004 | 0.924 ± 0.008 | nan           |

## X4: drift detection and recovery

| method           | setting         | bwt            | detect_delay_flows   | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total        | n_updates      |
|:-----------------|:----------------|:---------------|:---------------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:---------------|
| adaptquic        | stream          | -0.006 ± 0.004 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.734 ± 0.006  | 0.740 ± 0.008   | 0.686 ± 0.007 | 0.601 ± 0.005 | 0.675 ± 0.005 | 0.000 ± 0.000 | 0.194 ± 0.177 | 0.012 ± 0.011 | 5440.000 ± 1064.425 | 1.400 ± 0.548  |
| adaptquic        | stream_injected | -0.009 ± 0.003 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.730 ± 0.006  | 0.740 ± 0.008   | 0.686 ± 0.007 | 0.599 ± 0.005 | 0.669 ± 0.005 | 0.000 ± 0.000 | 0.323 ± 0.000 | 0.019 ± 0.000 | 6360.000 ± 814.248  | 1.800 ± 0.447  |
| adwin_only       | stream          | -0.008 ± 0.004 | 3800.000 ± 1604.681  | 1.000 ± 0.000 | 0.732 ± 0.007  | 0.740 ± 0.008   | 0.686 ± 0.004 | 0.600 ± 0.006 | 0.670 ± 0.005 | 0.000 ± 0.000 | 0.387 ± 0.144 | 0.023 ± 0.009 | 9240.000 ± 89.443   | 2.200 ± 0.447  |
| driftguard_style | stream          | -0.014 ± 0.009 | 7125.000 ± 4190.764  | 0.800 ± 0.447 | 0.725 ± 0.015  | 0.740 ± 0.008   | 0.678 ± 0.007 | 0.597 ± 0.005 | 0.667 ± 0.013 | 0.000 ± 0.000 | 0.194 ± 0.289 | 0.012 ± 0.017 | 4440.000 ± 909.945  | 1.400 ± 0.548  |
| mmd_only         | stream          | -0.042 ± 0.005 | 500.000 ± 0.000      | 1.000 ± 0.000 | 0.698 ± 0.010  | 0.740 ± 0.008   | 0.667 ± 0.003 | 0.583 ± 0.005 | 0.658 ± 0.008 | 0.660 ± 0.089 | 8.581 ± 0.586 | 0.385 ± 0.036 | 7640.000 ± 219.089  | 38.200 ± 1.095 |
| periodic_retrain | stream          | nan            | nan                  | nan           | nan            | nan             | 0.651 ± 0.005 | 0.610 ± 0.006 | 0.654 ± 0.006 | nan           | nan           | nan           | 39886.000 ± 0.000   | nan            |
| static           | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.740 ± 0.008  | 0.740 ± 0.008   | 0.681 ± 0.006 | 0.603 ± 0.006 | 0.675 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000       | 0.000 ± 0.000  |
| static           | stream_injected | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.740 ± 0.008  | 0.740 ± 0.008   | 0.681 ± 0.006 | 0.603 ± 0.006 | 0.675 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000       | 0.000 ± 0.000  |

## X5: QUIC-version shift

| method    | setting                 | macro_f1      |
|:----------|:------------------------|:--------------|
| adaptquic | b44_test|main_version   | 0.000 ± 0.000 |
| adaptquic | b44_test|other_versions | 0.019 ± 0.000 |
| adaptquic | b45_eval|main_version   | 0.000 ± 0.000 |
| adaptquic | b45_eval|other_versions | 0.019 ± 0.000 |
| adaptquic | b46_eval|main_version   | 0.000 ± 0.000 |
| adaptquic | b46_eval|other_versions | 0.000 ± 0.000 |
| adaptquic | b47_eval|main_version   | 0.000 ± 0.000 |
| adaptquic | b47_eval|other_versions | 0.016 ± 0.000 |
| rf        | b44_test|main_version   | 0.661 ± 0.001 |
| rf        | b44_test|other_versions | 0.209 ± 0.021 |
| rf        | b45_eval|main_version   | 0.572 ± 0.002 |
| rf        | b45_eval|other_versions | 0.150 ± 0.014 |
| rf        | b46_eval|main_version   | 0.515 ± 0.001 |
| rf        | b46_eval|other_versions | 0.176 ± 0.025 |
| rf        | b47_eval|main_version   | 0.565 ± 0.001 |
| rf        | b47_eval|other_versions | 0.111 ± 0.008 |

## X6: CPU latency (1 thread)

| method   | setting     |   decide_median_ms |   embed_median_ms |   median_ms |   p95_ms |   p99_ms |   peak_rss_mb |   pre_median_ms |   size_mb |   throughput_fps |
|:---------|:------------|-------------------:|------------------:|------------:|---------:|---------:|--------------:|----------------:|----------:|-----------------:|
| eager    | batch256    |            nan     |           nan     |     nan     |  nan     |  nan     |        nan    |         nan     |   nan     |         3612.1   |
| eager    | per_flow_b1 |              0.14  |             1.645 |       2.666 |    3.991 |    4.526 |        nan    |           0.874 |   nan     |          355.858 |
| jit      | per_flow_b1 |              0.146 |             1.133 |       2.166 |    3.141 |    3.553 |        nan    |           0.883 |   nan     |          441.487 |
| model    | size        |            nan     |           nan     |     nan     |  nan     |  nan     |       1528.94 |         nan     |     3.661 |          nan     |

## Ablation A1

| method        | setting   | auroc_u30     | f1_5way_k5    | f1_all_k5     |
|:--------------|:----------|:--------------|:--------------|:--------------|
| arcface       | fewshot   | 0.600 ± 0.013 | 0.814 ± 0.010 | 0.544 ± 0.011 |
| cross_entropy | fewshot   | 0.731 ± 0.007 | 0.814 ± 0.008 | 0.531 ± 0.006 |
| random_init   | fewshot   | 0.528 ± 0.012 | 0.493 ± 0.011 | 0.240 ± 0.009 |
| triplet       | fewshot   | 0.572 ± 0.010 | 0.636 ± 0.009 | 0.401 ± 0.008 |

## Ablation A2

| method     | setting   | bwt            | detect_delay_flows   | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total        | n_updates     |
|:-----------|:----------|:---------------|:---------------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:--------------|
| adapt_full | stream    | -0.008 ± 0.006 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.732 ± 0.006  | 0.740 ± 0.008   | 0.686 ± 0.006 | 0.601 ± 0.005 | 0.676 ± 0.006 | 0.000 ± 0.000 | 0.129 ± 0.177 | 0.008 ± 0.011 | 4940.000 ± 944.987  | 1.400 ± 0.548 |
| adapt_last | stream    | -0.003 ± 0.003 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.737 ± 0.010  | 0.740 ± 0.008   | 0.685 ± 0.007 | 0.602 ± 0.006 | 0.676 ± 0.006 | 0.000 ± 0.000 | 0.129 ± 0.177 | 0.008 ± 0.011 | 4780.000 ± 855.570  | 1.200 ± 0.447 |
| adapt_lora | stream    | -0.007 ± 0.005 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.733 ± 0.006  | 0.740 ± 0.008   | 0.686 ± 0.007 | 0.600 ± 0.005 | 0.674 ± 0.006 | 0.000 ± 0.000 | 0.258 ± 0.144 | 0.015 ± 0.009 | 5220.000 ± 1279.453 | 1.600 ± 0.548 |

## Ablation A5

| method        | setting   | bwt            | detect_delay_flows   | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total        | n_updates     |
|:--------------|:----------|:---------------|:---------------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:--------------|
| query_entropy | M100      | -0.005 ± 0.004 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.735 ± 0.010  | 0.740 ± 0.008   | 0.685 ± 0.006 | 0.599 ± 0.004 | 0.674 ± 0.006 | 0.000 ± 0.000 | 0.194 ± 0.289 | 0.012 ± 0.017 | 4860.000 ± 912.688  | 1.400 ± 0.548 |
| query_entropy | M200      | -0.007 ± 0.007 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.733 ± 0.008  | 0.740 ± 0.008   | 0.686 ± 0.007 | 0.601 ± 0.005 | 0.675 ± 0.007 | 0.000 ± 0.000 | 0.323 ± 0.228 | 0.019 ± 0.014 | 5340.000 ± 1425.833 | 1.800 ± 0.837 |
| query_entropy | M25       | -0.006 ± 0.005 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.734 ± 0.010  | 0.740 ± 0.008   | 0.681 ± 0.005 | 0.599 ± 0.005 | 0.674 ± 0.004 | 0.000 ± 0.000 | 0.258 ± 0.353 | 0.015 ± 0.021 | 4720.000 ± 883.601  | 1.600 ± 0.894 |
| query_entropy | M50       | -0.005 ± 0.003 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.735 ± 0.009  | 0.740 ± 0.008   | 0.682 ± 0.005 | 0.599 ± 0.004 | 0.673 ± 0.005 | 0.000 ± 0.000 | 0.194 ± 0.289 | 0.012 ± 0.017 | 4810.000 ± 822.648  | 1.400 ± 0.548 |
| query_random  | M100      | -0.004 ± 0.001 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.736 ± 0.008  | 0.740 ± 0.008   | 0.681 ± 0.006 | 0.600 ± 0.005 | 0.674 ± 0.005 | 0.000 ± 0.000 | 0.129 ± 0.289 | 0.008 ± 0.017 | 4920.000 ± 1059.245 | 1.200 ± 0.447 |
| query_random  | M200      | -0.005 ± 0.004 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.735 ± 0.008  | 0.740 ± 0.008   | 0.683 ± 0.006 | 0.599 ± 0.003 | 0.675 ± 0.006 | 0.000 ± 0.000 | 0.194 ± 0.433 | 0.012 ± 0.026 | 5220.000 ± 988.433  | 1.400 ± 0.894 |
| query_random  | M25       | -0.003 ± 0.001 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.737 ± 0.009  | 0.740 ± 0.008   | 0.681 ± 0.004 | 0.600 ± 0.006 | 0.674 ± 0.003 | 0.000 ± 0.000 | 0.065 ± 0.144 | 0.004 ± 0.009 | 4825.000 ± 1024.695 | 1.000 ± 0.000 |
| query_random  | M50       | -0.004 ± 0.004 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | 0.736 ± 0.009  | 0.740 ± 0.008   | 0.681 ± 0.004 | 0.600 ± 0.005 | 0.673 ± 0.004 | 0.000 ± 0.000 | 0.194 ± 0.289 | 0.012 ± 0.017 | 4970.000 ± 1096.928 | 1.400 ± 0.548 |

## Ablation A6

| method     | setting    | bwt            | detect_delay_flows   | detected      | f1_5way_k5    | f1_server_perturbed   | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total        | n_updates     |
|:-----------|:-----------|:---------------|:---------------------|:--------------|:--------------|:----------------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:--------------|
| jitter_off | robustness | nan            | nan                  | nan           | 0.819 ± 0.009 | 0.734 ± 0.009         | nan            | nan             | 0.684 ± 0.006 | 0.601 ± 0.005 | 0.676 ± 0.007 | nan           | nan           | nan           | nan                 | nan           |
| jitter_on  | robustness | nan            | nan                  | nan           | 0.822 ± 0.010 | 0.735 ± 0.009         | nan            | nan             | 0.681 ± 0.006 | 0.603 ± 0.006 | 0.675 ± 0.004 | nan           | nan           | nan           | nan                 | nan           |
| lora_r2    | stream     | -0.005 ± 0.001 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | nan           | nan                   | 0.735 ± 0.009  | 0.740 ± 0.008   | 0.684 ± 0.007 | 0.602 ± 0.005 | 0.677 ± 0.006 | 0.000 ± 0.000 | 0.194 ± 0.289 | 0.012 ± 0.017 | 4940.000 ± 1023.719 | 1.400 ± 0.548 |
| lora_r4    | stream     | -0.006 ± 0.004 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | nan           | nan                   | 0.734 ± 0.006  | 0.740 ± 0.008   | 0.686 ± 0.007 | 0.601 ± 0.005 | 0.675 ± 0.007 | 0.000 ± 0.000 | 0.194 ± 0.177 | 0.012 ± 0.011 | 5100.000 ± 1148.913 | 1.400 ± 0.548 |
| lora_r8    | stream     | -0.013 ± 0.007 | 6000.000 ± 2121.320  | 0.800 ± 0.447 | nan           | nan                   | 0.727 ± 0.004  | 0.740 ± 0.008   | 0.684 ± 0.007 | 0.598 ± 0.005 | 0.673 ± 0.003 | 0.000 ± 0.000 | 0.323 ± 0.395 | 0.019 ± 0.024 | 5000.000 ± 803.119  | 2.000 ± 1.225 |

## Significance tests (paired over seeds, Holm-corrected within experiment)

| exp       | comparison                          | setting         | metric              |   n |   mean_diff |      ci_lo |      ci_hi |   cohen_d | test     |      p |   p_holm | significant_holm   |
|:----------|:------------------------------------|:----------------|:--------------------|----:|------------:|-----------:|-----------:|----------:|:---------|-------:|---------:|:-------------------|
| x1        | rf vs 0                             | gap             | f1_gap              |   5 |      0.0715 |     0.0698 |     0.0734 |   29.406  | paired t | 0      |   0      | True               |
| x1        | adaptquic vs 0                      | gap             | f1_gap              |   5 |      0.0495 |     0.0428 |     0.0561 |    5.7378 | paired t | 0.0002 |   0.0002 | True               |
| x2        | adaptquic vs protonet_raw           | 5way_k1         | macro_f1            |   5 |      0.3212 |     0.313  |     0.3294 |   30.2579 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k1         | macro_f1            |   5 |      0.0533 |     0.0408 |     0.0615 |    3.8862 | Wilcoxon | 0.0625 |   0.595  | False              |
| x2        | adaptquic vs ce_proto               | 5way_k1         | macro_f1            |   5 |      0.0037 |     0.0012 |     0.0059 |    1.1774 | paired t | 0.058  |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k1         | macro_f1            |   5 |      0.2764 |     0.2634 |     0.2857 |   18.6136 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs finetune_full          | 5way_k1         | macro_f1            |   5 |      0.0231 |     0.011  |     0.0379 |    1.4217 | paired t | 0.0336 |   0.4941 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k3         | macro_f1            |   5 |      0.3043 |     0.2993 |     0.3093 |   44.0673 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k3         | macro_f1            |   5 |      0.0304 |     0.0269 |     0.0339 |    6.4259 | paired t | 0.0001 |   0.0029 | True               |
| x2        | adaptquic vs ce_proto               | 5way_k3         | macro_f1            |   5 |      0.0132 |     0.0101 |     0.0174 |    2.6714 | paired t | 0.0039 |   0.075  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k3         | macro_f1            |   5 |      0.2168 |     0.2129 |     0.2209 |   41.0357 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full          | 5way_k3         | macro_f1            |   5 |      0.0188 |     0.0067 |     0.0314 |    1.1084 | paired t | 0.0683 |   0.595  | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k5         | macro_f1            |   5 |      0.2871 |     0.2785 |     0.2951 |   27.5433 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k5         | macro_f1            |   5 |      0.0303 |     0.0212 |     0.0402 |    2.4515 | paired t | 0.0054 |   0.0971 | False              |
| x2        | adaptquic vs ce_proto               | 5way_k5         | macro_f1            |   5 |      0.0095 |     0.0056 |     0.0134 |    1.8266 | Wilcoxon | 0.0625 |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k5         | macro_f1            |   5 |      0.1873 |     0.1806 |     0.1971 |   17.8494 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs finetune_full          | 5way_k5         | macro_f1            |   5 |     -0.0058 |    -0.0097 |    -0.0021 |   -1.2075 | paired t | 0.0541 |   0.595  | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k10        | macro_f1            |   5 |      0.2527 |     0.2457 |     0.2591 |   29.5859 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k10        | macro_f1            |   5 |      0.0295 |     0.0203 |     0.0389 |    2.3789 | paired t | 0.006  |   0.1021 | False              |
| x2        | adaptquic vs ce_proto               | 5way_k10        | macro_f1            |   5 |      0.009  |    -0.0003 |     0.0165 |    0.8322 | paired t | 0.1363 |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k10        | macro_f1            |   5 |      0.1431 |     0.1379 |     0.1478 |   21.6711 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full          | 5way_k10        | macro_f1            |   5 |     -0.0101 |    -0.0153 |    -0.0035 |   -1.2565 | paired t | 0.0483 |   0.5801 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k15        | macro_f1            |   5 |      0.2443 |     0.2377 |     0.2509 |   29.1347 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k15        | macro_f1            |   5 |      0.0297 |     0.0204 |     0.037  |    2.7649 | paired t | 0.0035 |   0.0696 | False              |
| x2        | adaptquic vs ce_proto               | 5way_k15        | macro_f1            |   5 |      0.0079 |     0.0053 |     0.0105 |    2.3473 | paired t | 0.0063 |   0.1021 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k15        | macro_f1            |   5 |      0.123  |     0.1166 |     0.1301 |   13.9342 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs finetune_full          | 5way_k15        | macro_f1            |   5 |     -0.0156 |    -0.0362 |     0.0049 |   -0.5795 | paired t | 0.2648 |   0.595  | False              |
| x2        | adaptquic vs protonet_raw           | all_k1          | macro_f1            |   5 |      0.2041 |     0.1981 |     0.2119 |   23.5022 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs ce_proto               | all_k1          | macro_f1            |   5 |     -0.0074 |    -0.0153 |     0.0005 |   -0.7244 | paired t | 0.1806 |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k1          | macro_f1            |   5 |      0.1748 |     0.1628 |     0.1904 |    9.3522 | paired t | 0      |   0.0007 | True               |
| x2        | adaptquic vs protonet_raw           | all_k3          | macro_f1            |   5 |      0.2321 |     0.2222 |     0.241  |   18.8494 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto               | all_k3          | macro_f1            |   5 |      0.0112 |    -0.0001 |     0.0233 |    0.7731 | paired t | 0.1589 |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k3          | macro_f1            |   5 |      0.1658 |     0.1542 |     0.1779 |   11.0848 | paired t | 0      |   0.0004 | True               |
| x2        | adaptquic vs protonet_raw           | all_k5          | macro_f1            |   5 |      0.2366 |     0.2234 |     0.2463 |   15.9967 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto               | all_k5          | macro_f1            |   5 |      0.0143 |     0.0063 |     0.0213 |    1.4305 | paired t | 0.0329 |   0.4941 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k5          | macro_f1            |   5 |      0.1446 |     0.1325 |     0.1559 |    9.3039 | paired t | 0      |   0.0007 | True               |
| x2        | adaptquic vs protonet_raw           | all_k10         | macro_f1            |   5 |      0.236  |     0.2205 |     0.2464 |   13.9549 | Wilcoxon | 0.0625 |   0.595  | False              |
| x2        | adaptquic vs ce_proto               | all_k10         | macro_f1            |   5 |      0.012  |     0.002  |     0.0194 |    1.0511 | paired t | 0.0785 |   0.595  | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k10         | macro_f1            |   5 |      0.1107 |     0.1019 |     0.12   |    9.6369 | paired t | 0      |   0.0007 | True               |
| x2        | adaptquic vs protonet_raw           | all_k15         | macro_f1            |   5 |      0.2295 |     0.2175 |     0.2383 |   16.3675 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto               | all_k15         | macro_f1            |   5 |      0.0183 |     0.0075 |     0.029  |    1.2976 | paired t | 0.044  |   0.5726 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k15         | macro_f1            |   5 |      0.0972 |     0.0846 |     0.1066 |    6.9191 | paired t | 0.0001 |   0.0022 | True               |
| x3        | adaptquic_gate vs msp               | indist_u10      | auroc               |   5 |     -0.1151 |    -0.1301 |    -0.1001 |   -5.7211 | paired t | 0.0002 |   0.0063 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u10      | auroc               |   5 |     -0.1258 |    -0.1388 |    -0.1128 |   -7.5681 | paired t | 0.0001 |   0.0024 | True               |
| x3        | adaptquic_gate vs msp               | indist_u20      | auroc               |   5 |     -0.114  |    -0.1244 |    -0.1034 |   -8.3019 | paired t | 0      |   0.0017 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u20      | auroc               |   5 |     -0.1245 |    -0.1335 |    -0.1153 |  -10.3856 | paired t | 0      |   0.0008 | True               |
| x3        | adaptquic_gate vs msp               | indist_u30      | auroc               |   5 |     -0.1097 |    -0.1202 |    -0.0982 |   -7.5919 | Wilcoxon | 0.0625 |   0.5461 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u30      | auroc               |   5 |     -0.1216 |    -0.1298 |    -0.1118 |  -10.3942 | paired t | 0      |   0.0008 | True               |
| x3        | adaptquic_gate vs msp               | indist_u40      | auroc               |   5 |     -0.1159 |    -0.1237 |    -0.1068 |  -10.7434 | paired t | 0      |   0.0007 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u40      | auroc               |   5 |     -0.1259 |    -0.1332 |    -0.1174 |  -12.041  | paired t | 0      |   0.0005 | True               |
| x3        | adaptquic_gate vs msp               | indist_u50      | auroc               |   5 |     -0.1127 |    -0.1224 |    -0.102  |   -8.185  | paired t | 0.0001 |   0.0018 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u50      | auroc               |   5 |     -0.1247 |    -0.1326 |    -0.1152 |  -10.3434 | paired t | 0      |   0.0008 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u10    | auroc               |   5 |      0.047  |     0.0394 |     0.059  |    3.5623 | paired t | 0.0013 |   0.0245 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u10    | auroc               |   5 |     -0.0138 |    -0.022  |    -0.0041 |   -1.1583 | paired t | 0.0607 |   0.5461 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u20    | auroc               |   5 |      0.0482 |     0.0401 |     0.0579 |    4.1783 | paired t | 0.0007 |   0.0168 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u20    | auroc               |   5 |     -0.0127 |    -0.0203 |    -0.0051 |   -1.2656 | paired t | 0.0474 |   0.4735 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u30    | auroc               |   5 |      0.0465 |     0.0391 |     0.0528 |    4.9339 | paired t | 0.0004 |   0.01   | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u30    | auroc               |   5 |     -0.0142 |    -0.0211 |    -0.0079 |   -1.532  | paired t | 0.0266 |   0.2931 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u40    | auroc               |   5 |      0.0468 |     0.0399 |     0.0519 |    6.0677 | paired t | 0.0002 |   0.0055 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u40    | auroc               |   5 |     -0.0157 |    -0.0233 |    -0.0103 |   -1.7967 | paired t | 0.0159 |   0.1908 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u50    | auroc               |   5 |      0.0448 |     0.034  |     0.0524 |    3.6145 | paired t | 0.0013 |   0.0245 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u50    | auroc               |   5 |     -0.0147 |    -0.0254 |    -0.0083 |   -1.2598 | Wilcoxon | 0.0625 |   0.5461 | False              |
| x3        | adaptquic_gate vs msp               | indist_u10      | fpr95               |   5 |      0.0467 |     0.0312 |     0.0637 |    2.1818 | paired t | 0.0082 |   0.1062 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u10      | fpr95               |   5 |      0.0439 |     0.038  |     0.0498 |    5.7703 | paired t | 0.0002 |   0.0063 | True               |
| x3        | adaptquic_gate vs msp               | indist_u20      | fpr95               |   5 |      0.0549 |     0.0483 |     0.0632 |    5.7954 | paired t | 0.0002 |   0.0063 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u20      | fpr95               |   5 |      0.0517 |     0.042  |     0.0634 |    3.6501 | paired t | 0.0012 |   0.0245 | True               |
| x3        | adaptquic_gate vs msp               | indist_u30      | fpr95               |   5 |      0.0482 |     0.038  |     0.057  |    3.7568 | paired t | 0.0011 |   0.0231 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u30      | fpr95               |   5 |      0.046  |     0.0395 |     0.0524 |    5.7396 | paired t | 0.0002 |   0.0063 | True               |
| x3        | adaptquic_gate vs msp               | indist_u40      | fpr95               |   5 |      0.0495 |     0.0418 |     0.0583 |    4.6831 | paired t | 0.0005 |   0.0118 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u40      | fpr95               |   5 |      0.0492 |     0.0433 |     0.057  |    5.2905 | paired t | 0.0003 |   0.0079 | True               |
| x3        | adaptquic_gate vs msp               | indist_u50      | fpr95               |   5 |      0.0513 |     0.0412 |     0.0611 |    4.2239 | paired t | 0.0007 |   0.0168 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u50      | fpr95               |   5 |      0.0511 |     0.0464 |     0.0578 |    6.926  | Wilcoxon | 0.0625 |   0.5461 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u10    | fpr95               |   5 |     -0.0386 |    -0.05   |    -0.0265 |   -2.5374 | paired t | 0.0048 |   0.0714 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u10    | fpr95               |   5 |      0.0107 |     0.0032 |     0.0182 |    1.1148 | paired t | 0.0673 |   0.5461 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u20    | fpr95               |   5 |     -0.0361 |    -0.0476 |    -0.0263 |   -2.7009 | paired t | 0.0038 |   0.0606 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u20    | fpr95               |   5 |      0.0099 |    -0.0008 |     0.0207 |    0.7002 | paired t | 0.1925 |   0.5774 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u30    | fpr95               |   5 |     -0.0383 |    -0.0464 |    -0.0315 |   -4.1108 | paired t | 0.0008 |   0.0171 | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u30    | fpr95               |   5 |      0.0082 |     0.0006 |     0.0157 |    0.8293 | paired t | 0.1373 |   0.5492 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u40    | fpr95               |   5 |     -0.04   |    -0.0534 |    -0.0282 |   -2.529  | paired t | 0.0048 |   0.0714 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u40    | fpr95               |   5 |      0.0065 |    -0.0077 |     0.0199 |    0.36   | paired t | 0.4659 |   0.7395 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u50    | fpr95               |   5 |     -0.0385 |    -0.0505 |    -0.0285 |   -2.769  | paired t | 0.0035 |   0.0588 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u50    | fpr95               |   5 |      0.0071 |    -0.0049 |     0.0188 |    0.4515 | paired t | 0.3698 |   0.7395 | False              |
| x4        | adaptquic vs static                 | stream          | f1_w45              |   5 |      0.0052 |     0.0018 |     0.0077 |    1.4086 | paired t | 0.0345 |   0.6904 | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w45              |   5 |      0.019  |     0.0159 |     0.0222 |    4.6983 | paired t | 0.0005 |   0.013  | True               |
| x4        | adaptquic vs adwin_only             | stream          | f1_w45              |   5 |     -0.0002 |    -0.0034 |     0.0022 |   -0.045  | paired t | 0.9247 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w45              |   5 |      0.0081 |     0.0041 |     0.0123 |    1.5725 | paired t | 0.0245 |   0.5152 | False              |
| x4        | adaptquic vs static                 | stream          | f1_w46              |   5 |     -0.0026 |    -0.0033 |    -0.0019 |   -3.1826 | paired t | 0.0021 |   0.0536 | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w46              |   5 |      0.0177 |     0.016  |     0.0198 |    6.7611 | paired t | 0.0001 |   0.0035 | True               |
| x4        | adaptquic vs adwin_only             | stream          | f1_w46              |   5 |      0.0004 |    -0.0007 |     0.0017 |    0.2649 | paired t | 0.5855 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w46              |   5 |      0.0038 |     0.0029 |     0.0048 |    3.0616 | paired t | 0.0024 |   0.0596 | False              |
| x4        | adaptquic vs static                 | stream          | f1_w47              |   5 |     -0.0005 |    -0.0036 |     0.0029 |   -0.1084 | paired t | 0.8204 |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w47              |   5 |      0.017  |     0.0146 |     0.0194 |    5.4665 | paired t | 0.0003 |   0.0077 | True               |
| x4        | adaptquic vs adwin_only             | stream          | f1_w47              |   5 |      0.005  |     0.0021 |     0.0088 |    1.1668 | paired t | 0.0595 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w47              |   5 |      0.0083 |     0.0026 |     0.0148 |    1.0113 | paired t | 0.0865 |   1      | False              |
| x4        | adaptquic vs static                 | stream          | f1_w44_after        |   5 |     -0.0059 |    -0.0093 |    -0.0028 |   -1.3558 | paired t | 0.0387 |   0.7356 | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w44_after        |   5 |      0.036  |     0.0322 |     0.0391 |    8.1327 | paired t | 0.0001 |   0.0017 | True               |
| x4        | adaptquic vs adwin_only             | stream          | f1_w44_after        |   5 |      0.0019 |    -0.0004 |     0.0044 |    0.6177 | paired t | 0.2394 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w44_after        |   5 |      0.0083 |     0.0025 |     0.017  |    0.8513 | Wilcoxon | 0.0625 |   1      | False              |
| x4        | adaptquic vs static                 | stream          | labels_total        |   5 |   5440      |  4640      |  6240      |    5.1107 | paired t | 0.0003 |   0.0097 | True               |
| x4        | adaptquic vs mmd_only               | stream          | labels_total        |   5 |  -2200      | -3120      | -1280      |   -1.7757 | paired t | 0.0165 |   0.3637 | False              |
| x4        | adaptquic vs adwin_only             | stream          | labels_total        |   5 |  -3800      | -4600      | -3000      |   -3.5827 | paired t | 0.0013 |   0.0356 | True               |
| x4        | adaptquic vs driftguard_style       | stream          | labels_total        |   5 |   1000      |  -282      |  2340      |    0.6103 | paired t | 0.2441 |   1      | False              |
| x4        | adaptquic vs static                 | stream          | far_stable          |   5 |      0.0115 |     0.0038 |     0.0192 |    1.0954 | Wilcoxon | 0.25   |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | far_stable          |   5 |     -0.3731 |    -0.4    |    -0.3462 |  -10.6793 | paired t | 0      |   0.0006 | True               |
| x4        | adaptquic vs adwin_only             | stream          | far_stable          |   5 |     -0.0115 |    -0.0269 |     0      |   -0.6708 | Wilcoxon | 0.5    |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | far_stable          |   5 |      0      |    -0.0115 |     0.0115 |    0      | paired t | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | far_control         |   5 |     -0.66   |    -0.7    |    -0.58   |   -7.379  | Wilcoxon | 0.0625 |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | detect_delay_flows  |   0 |    nan      |   nan      |   nan      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | detect_delay_flows  |   4 |   5500      |  3750      |  7250      |    2.5927 | paired t | 0.0139 |   0.3203 | False              |
| x4        | adaptquic vs adwin_only             | stream          | detect_delay_flows  |   4 |   2375      |  -750      |  5500      |    0.6188 | paired t | 0.3039 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | detect_delay_flows  |   3 |   -500      | -4500      |  3000      |   -0.1325 | paired t | 0.8399 |   1      | False              |
| x4        | adaptquic vs static                 | stream_injected | f1_w46              |   5 |     -0.004  |    -0.0052 |    -0.0029 |   -2.5887 | paired t | 0.0044 |   0.1062 | False              |
| a1        | arcface vs cross_entropy            | fewshot         | f1_5way_k5          |   5 |     -0.0003 |    -0.0092 |     0.0108 |   -0.0258 | paired t | 0.9568 |   0.9568 | False              |
| a1        | arcface vs triplet                  | fewshot         | f1_5way_k5          |   5 |      0.1781 |     0.1664 |     0.1882 |   13.1628 | paired t | 0      |   0.0001 | True               |
| a1        | arcface vs random_init              | fewshot         | f1_5way_k5          |   5 |      0.3214 |     0.3153 |     0.328  |   38.3426 | paired t | 0      |   0      | True               |
| a1        | arcface vs cross_entropy            | fewshot         | f1_all_k5           |   5 |      0.0136 |     0.004  |     0.0235 |    1.0902 | paired t | 0.0714 |   0.1428 | False              |
| a1        | arcface vs triplet                  | fewshot         | f1_all_k5           |   5 |      0.1426 |     0.1319 |     0.1533 |   10.1795 | paired t | 0      |   0.0001 | True               |
| a1        | arcface vs random_init              | fewshot         | f1_all_k5           |   5 |      0.3045 |     0.2933 |     0.3137 |   23.7833 | paired t | 0      |   0      | True               |
| a1        | arcface vs cross_entropy            | fewshot         | auroc_u30           |   5 |     -0.1318 |    -0.1414 |    -0.1221 |  -10.0807 | paired t | 0      |   0.0001 | True               |
| a1        | arcface vs triplet                  | fewshot         | auroc_u30           |   5 |      0.0276 |     0.0188 |     0.0348 |    2.64   | paired t | 0.0041 |   0.0124 | True               |
| a1        | arcface vs random_init              | fewshot         | auroc_u30           |   5 |      0.0712 |     0.0528 |     0.0887 |    3.0214 | paired t | 0.0025 |   0.01   | True               |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w45              |   5 |     -0.0002 |    -0.0033 |     0.003  |   -0.0461 | paired t | 0.9228 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w45              |   5 |      0.001  |    -0      |     0.0023 |    0.6602 | paired t | 0.2139 |   1      | False              |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w46              |   5 |     -0.001  |    -0.0037 |     0.0021 |   -0.2679 | paired t | 0.5814 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w46              |   5 |     -0.0019 |    -0.0039 |     0.0001 |   -0.7174 | paired t | 0.184  |   1      | False              |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w47              |   5 |     -0.002  |    -0.0039 |     0.0004 |   -0.7131 | paired t | 0.186  |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w47              |   5 |     -0.0019 |    -0.0064 |     0.0023 |   -0.3296 | paired t | 0.502  |   1      | False              |
| a2        | adapt_lora vs adapt_full            | stream          | bwt                 |   5 |      0.0009 |    -0.0001 |     0.002  |    0.6909 | paired t | 0.1973 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | bwt                 |   5 |     -0.0038 |    -0.0083 |     0.0009 |   -0.6428 | paired t | 0.224  |   1      | False              |
| a5        | query_entropy vs query_random       | M25             | f1_w45              |   5 |      0.0001 |    -0.0013 |     0.0017 |    0.0396 | paired t | 0.9337 |   0.9777 | False              |
| a5        | query_entropy vs query_random       | M25             | f1_w46              |   5 |     -0.0012 |    -0.0023 |     0.0001 |   -0.7635 | paired t | 0.163  |   0.9777 | False              |
| a5        | query_entropy vs query_random       | M50             | f1_w45              |   5 |      0.0008 |    -0.0001 |     0.0021 |    0.5281 | paired t | 0.3031 |   0.9777 | False              |
| a5        | query_entropy vs query_random       | M50             | f1_w46              |   5 |     -0.0011 |    -0.0027 |    -0      |   -0.6255 | paired t | 0.2345 |   0.9777 | False              |
| a5        | query_entropy vs query_random       | M100            | f1_w45              |   5 |      0.0037 |     0.0014 |     0.0057 |    1.4022 | paired t | 0.035  |   0.28   | False              |
| a5        | query_entropy vs query_random       | M100            | f1_w46              |   5 |     -0.0012 |    -0.0029 |    -0      |   -0.6612 | paired t | 0.2134 |   0.9777 | False              |
| a5        | query_entropy vs query_random       | M200            | f1_w45              |   5 |      0.0031 |     0.001  |     0.0054 |    1.0659 | paired t | 0.0757 |   0.53   | False              |
| a5        | query_entropy vs query_random       | M200            | f1_w46              |   5 |      0.0016 |    -0.0001 |     0.0034 |    0.7266 | paired t | 0.1796 |   0.9777 | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w45              |   5 |     -0.0035 |    -0.0071 |    -0.0007 |   -0.8323 | paired t | 0.1362 |   0.6812 | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w46              |   5 |      0.0021 |    -0.0008 |     0.0047 |    0.5577 | paired t | 0.2804 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w47              |   5 |     -0.0005 |    -0.0058 |     0.0054 |   -0.0694 | paired t | 0.8842 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_server_perturbed |   5 |      0.0012 |    -0.0066 |     0.0084 |    0.1226 | paired t | 0.7975 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_5way_k5          |   5 |      0.003  |    -0.0091 |     0.0148 |    0.1963 | paired t | 0.6834 |   1      | False              |
| baselines | adaptquic_proto vs rf               | b44_test        | macro_f1            |   5 |      0.0646 |     0.0601 |     0.0691 |   11.0727 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs mlp              | b44_test        | macro_f1            |   5 |      0.0647 |     0.0615 |     0.0675 |   16.3712 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b44_test        | macro_f1            |   5 |      0.2141 |     0.2069 |     0.2235 |   20.3061 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce        | b44_test        | macro_f1            |   5 |     -0.0166 |    -0.0214 |    -0.012  |   -2.714  | paired t | 0.0037 |   0.0223 | True               |
| baselines | adaptquic_proto vs arcface_knn_e2   | b44_test        | macro_f1            |   5 |     -0.0005 |    -0.0028 |     0.0016 |   -0.1795 | paired t | 0.7086 |   0.7086 | False              |
| baselines | adaptquic_proto vs rf               | b45_eval        | macro_f1            |   5 |      0.0885 |     0.0842 |     0.094  |   14.1135 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs mlp              | b45_eval        | macro_f1            |   5 |      0.067  |     0.0635 |     0.0707 |   14.0422 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b45_eval        | macro_f1            |   5 |      0.2126 |     0.2035 |     0.2245 |   16.26   | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs resnet_ce        | b45_eval        | macro_f1            |   5 |     -0.0062 |    -0.0121 |     0.0007 |   -0.7677 | paired t | 0.1612 |   0.3224 | False              |
| baselines | adaptquic_proto vs arcface_knn_e2   | b45_eval        | macro_f1            |   5 |      0.0072 |     0.0054 |     0.0093 |    2.8495 | paired t | 0.0031 |   0.0218 | True               |
| baselines | adaptquic_proto vs rf               | b46_eval        | macro_f1            |   5 |      0.0751 |     0.0704 |     0.0797 |   12.4668 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs mlp              | b46_eval        | macro_f1            |   5 |      0.064  |     0.0594 |     0.0679 |   12.0093 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b46_eval        | macro_f1            |   5 |      0.1764 |     0.1668 |     0.1872 |   13.4309 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs resnet_ce        | b46_eval        | macro_f1            |   5 |     -0.0047 |    -0.0077 |    -0.0018 |   -1.2416 | paired t | 0.05   |   0.2    | False              |
| baselines | adaptquic_proto vs arcface_knn_e2   | b46_eval        | macro_f1            |   5 |      0.009  |     0.0081 |     0.0098 |    7.902  | paired t | 0.0001 |   0.0005 | True               |
| baselines | adaptquic_proto vs rf               | b47_eval        | macro_f1            |   5 |      0.0936 |     0.0906 |     0.0967 |   22.9059 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp              | b47_eval        | macro_f1            |   5 |      0.0697 |     0.0667 |     0.0726 |   19.6238 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b47_eval        | macro_f1            |   5 |      0.2133 |     0.2016 |     0.2256 |   13.7422 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs resnet_ce        | b47_eval        | macro_f1            |   5 |     -0.0061 |    -0.0103 |    -0.0021 |   -1.1916 | paired t | 0.0561 |   0.2    | False              |
| baselines | adaptquic_proto vs arcface_knn_e2   | b47_eval        | macro_f1            |   5 |      0.0064 |     0.0042 |     0.0087 |    2.1815 | paired t | 0.0082 |   0.0409 | True               |
| a3        | gate_on vs gate_off                 | indist_u10      | openset_f1          |   5 |      0.0037 |     0.0019 |     0.0053 |    1.6875 | paired t | 0.0195 |   0.0391 | True               |
| a3        | gate_on vs gate_off                 | indist_u30      | openset_f1          |   5 |      0.0101 |     0.0082 |     0.0118 |    4.3166 | paired t | 0.0006 |   0.0019 | True               |
| a3        | gate_on vs gate_off                 | indist_u50      | openset_f1          |   5 |      0.0157 |     0.0134 |     0.0173 |    5.9251 | Wilcoxon | 0.0625 |   0.0625 | False              |

## Phase 2 targets

| target                                                            | value                         | met   |
|:------------------------------------------------------------------|:------------------------------|:------|
| T1 few-shot within 5 pts of supervised upper bound (22-way, K=15) | 0.590 vs 0.763 (gap 17.3 pts) | False |
| T2a macro-F1 on W45 within 5 pts of W44 baseline after adaptation | 0.686 vs 0.740                | False |
| T2b false-alarm rate < 5% on stable weeks (and W44 control)       | stable 0.012 / control 0.000  | True  |
| T3 median per-flow latency <= 5 ms (1 CPU thread)                 | 2.67 ms (p95 3.99)            | True  |

## Comparison with existing research (not like-for-like; see caveats)

| paper                                   | reported                                                 | ours                                                   | caveat                                                     |
|:----------------------------------------|:---------------------------------------------------------|:-------------------------------------------------------|:-----------------------------------------------------------|
| E2 Universal Embedding (Luxemburk 2025) | 94.83% acc., unseen domains (SNI), 33.7M flows           | closed-set b44_test: acc 0.767, F1 0.740               | different task (domain recognition), data scale, class set |
| E4 Taming Volatility (Jozsa 2025)       | 95.2% macro-F1 (federated, 7 classes); 97.5% centralised | our MLP baseline, b44_test: F1 0.675                   | 7 service classes, 2 weeks, federated                      |
| E5 CL-MetaFlow (Li 2025)                | 0.620 macro-F1, 5-way 5-shot                             | AdaptQUIC 5-way 5-shot (novel QUIC services): F1 0.821 | VPN/Tor TCP data, not QUIC; different classes              |
| E9 Pettorru (2025)                      | 91.55% acc., compact CNN, 5 classes                      | our E9-style CNN, b44_test: acc 0.585                  | UC Davis QUIC, 5 Google services, random split             |
