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
| adaptquic_proto | b44_test  | 0.769 ± 0.004 | 0.764 ± 0.004 | 0.742 ± 0.004 |
| adaptquic_proto | b45_eval  | 0.684 ± 0.002 | 0.678 ± 0.002 | 0.684 ± 0.001 |
| adaptquic_proto | b46_eval  | 0.628 ± 0.002 | 0.621 ± 0.002 | 0.605 ± 0.002 |
| adaptquic_proto | b47_eval  | 0.681 ± 0.002 | 0.675 ± 0.002 | 0.676 ± 0.002 |
| arcface_knn_e2  | b44_test  | 0.774 ± 0.003 | 0.769 ± 0.003 | 0.742 ± 0.003 |
| arcface_knn_e2  | b45_eval  | 0.681 ± 0.002 | 0.675 ± 0.002 | 0.674 ± 0.001 |
| arcface_knn_e2  | b46_eval  | 0.632 ± 0.002 | 0.625 ± 0.002 | 0.597 ± 0.002 |
| arcface_knn_e2  | b47_eval  | 0.679 ± 0.003 | 0.673 ± 0.003 | 0.668 ± 0.002 |
| cnn1d_e9        | b44_test  | 0.584 ± 0.007 | 0.576 ± 0.007 | 0.524 ± 0.008 |
| cnn1d_e9        | b45_eval  | 0.493 ± 0.004 | 0.483 ± 0.004 | 0.467 ± 0.005 |
| cnn1d_e9        | b46_eval  | 0.462 ± 0.006 | 0.452 ± 0.006 | 0.427 ± 0.007 |
| cnn1d_e9        | b47_eval  | 0.490 ± 0.008 | 0.480 ± 0.008 | 0.459 ± 0.007 |
| mlp             | b44_test  | 0.716 ± 0.003 | 0.710 ± 0.003 | 0.675 ± 0.004 |
| mlp             | b45_eval  | 0.624 ± 0.003 | 0.617 ± 0.003 | 0.614 ± 0.002 |
| mlp             | b46_eval  | 0.577 ± 0.005 | 0.570 ± 0.005 | 0.539 ± 0.003 |
| mlp             | b47_eval  | 0.622 ± 0.004 | 0.615 ± 0.005 | 0.606 ± 0.005 |
| resnet_ce       | b44_test  | 0.797 ± 0.003 | 0.793 ± 0.003 | 0.758 ± 0.003 |
| resnet_ce       | b45_eval  | 0.702 ± 0.003 | 0.696 ± 0.003 | 0.688 ± 0.003 |
| resnet_ce       | b46_eval  | 0.650 ± 0.003 | 0.643 ± 0.003 | 0.607 ± 0.004 |
| resnet_ce       | b47_eval  | 0.697 ± 0.005 | 0.692 ± 0.005 | 0.680 ± 0.005 |
| rf              | b44_test  | 0.717 ± 0.001 | 0.711 ± 0.001 | 0.675 ± 0.003 |
| rf              | b45_eval  | 0.604 ± 0.000 | 0.596 ± 0.000 | 0.592 ± 0.001 |
| rf              | b46_eval  | 0.562 ± 0.001 | 0.554 ± 0.001 | 0.528 ± 0.001 |
| rf              | b47_eval  | 0.597 ± 0.001 | 0.589 ± 0.001 | 0.582 ± 0.001 |

## X1: random vs forward-chained split

| method    | setting      | f1_gap        | macro_f1      |
|:----------|:-------------|:--------------|:--------------|
| adaptquic | gap          | 0.051 ± 0.002 | nan           |
| adaptquic | random       | nan           | 0.706 ± 0.002 |
| adaptquic | temporal_w45 | nan           | 0.684 ± 0.001 |
| adaptquic | temporal_w46 | nan           | 0.605 ± 0.002 |
| adaptquic | temporal_w47 | nan           | 0.676 ± 0.002 |
| rf        | gap          | 0.072 ± 0.002 | nan           |
| rf        | random       | nan           | 0.639 ± 0.002 |
| rf        | temporal_w45 | nan           | 0.592 ± 0.001 |
| rf        | temporal_w46 | nan           | 0.528 ± 0.001 |
| rf        | temporal_w47 | nan           | 0.582 ± 0.001 |

## X2: few-shot macro-F1

| method                 | setting   | macro_f1      |
|:-----------------------|:----------|:--------------|
| adaptquic              | 5way_k1   | 0.690 ± 0.013 |
| adaptquic              | 5way_k10  | 0.843 ± 0.004 |
| adaptquic              | 5way_k15  | 0.851 ± 0.007 |
| adaptquic              | 5way_k3   | 0.792 ± 0.003 |
| adaptquic              | 5way_k5   | 0.820 ± 0.008 |
| adaptquic              | all_k1    | 0.398 ± 0.006 |
| adaptquic              | all_k10   | 0.571 ± 0.012 |
| adaptquic              | all_k15   | 0.586 ± 0.015 |
| adaptquic              | all_k3    | 0.511 ± 0.013 |
| adaptquic              | all_k5    | 0.537 ± 0.015 |
| ce_proto               | 5way_k1   | 0.686 ± 0.008 |
| ce_proto               | 5way_k10  | 0.833 ± 0.006 |
| ce_proto               | 5way_k15  | 0.845 ± 0.005 |
| ce_proto               | 5way_k3   | 0.781 ± 0.005 |
| ce_proto               | 5way_k5   | 0.812 ± 0.005 |
| ce_proto               | all_k1    | 0.400 ± 0.007 |
| ce_proto               | all_k10   | 0.564 ± 0.001 |
| ce_proto               | all_k15   | 0.575 ± 0.002 |
| ce_proto               | all_k3    | 0.505 ± 0.008 |
| ce_proto               | all_k5    | 0.525 ± 0.004 |
| finetune_full          | 5way_k1   | 0.671 ± 0.020 |
| finetune_full          | 5way_k10  | 0.849 ± 0.009 |
| finetune_full          | 5way_k15  | 0.871 ± 0.017 |
| finetune_full          | 5way_k3   | 0.768 ± 0.015 |
| finetune_full          | 5way_k5   | 0.828 ± 0.010 |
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
| supervised_upper       | all_full  | 0.763 ± 0.005 |
| triplet_proto_cdtf_stp | 5way_k1   | 0.412 ± 0.010 |
| triplet_proto_cdtf_stp | 5way_k10  | 0.700 ± 0.005 |
| triplet_proto_cdtf_stp | 5way_k15  | 0.729 ± 0.008 |
| triplet_proto_cdtf_stp | 5way_k3   | 0.575 ± 0.006 |
| triplet_proto_cdtf_stp | 5way_k5   | 0.634 ± 0.009 |
| triplet_proto_cdtf_stp | all_k1    | 0.219 ± 0.013 |
| triplet_proto_cdtf_stp | all_k10   | 0.463 ± 0.008 |
| triplet_proto_cdtf_stp | all_k15   | 0.493 ± 0.004 |
| triplet_proto_cdtf_stp | all_k3    | 0.347 ± 0.006 |
| triplet_proto_cdtf_stp | all_k5    | 0.397 ± 0.013 |

## X3: open-set rejection

| method         | setting      | aupr          | auroc         | fpr95         | openset_f1    |
|:---------------|:-------------|:--------------|:--------------|:--------------|:--------------|
| adaptquic_gate | indist_u30   | 0.463 ± 0.007 | 0.705 ± 0.004 | 0.875 ± 0.012 | nan           |
| adaptquic_gate | temporal_u30 | 0.341 ± 0.005 | 0.574 ± 0.007 | 0.947 ± 0.004 | nan           |
| gate_off       | indist_u30   | nan           | nan           | nan           | 0.621 ± 0.005 |
| gate_off       | temporal_u30 | nan           | nan           | nan           | 0.530 ± 0.001 |
| gate_on        | indist_u30   | nan           | nan           | nan           | 0.631 ± 0.005 |
| gate_on        | temporal_u30 | nan           | nan           | nan           | 0.537 ± 0.001 |
| knn_dist_ce    | indist_u30   | 0.478 ± 0.006 | 0.724 ± 0.004 | 0.852 ± 0.010 | nan           |
| knn_dist_ce    | temporal_u30 | 0.409 ± 0.006 | 0.636 ± 0.002 | 0.880 ± 0.008 | nan           |
| msp            | indist_u30   | 0.465 ± 0.004 | 0.711 ± 0.004 | 0.870 ± 0.013 | nan           |
| msp            | temporal_u30 | 0.347 ± 0.006 | 0.571 ± 0.004 | 0.931 ± 0.008 | nan           |

## X4: drift detection and recovery

| method           | setting         | bwt            | detect_delay_flows   | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_total        | n_updates     |
|:-----------------|:----------------|:---------------|:---------------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:--------------|
| adaptquic        | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.742 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.605 ± 0.002 | 0.676 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 20.000 ± 44.721     | 0.000 ± 0.000 |
| adaptquic        | stream_injected | -0.010 ± 0.005 | nan                  | 0.000 ± 0.000 | 0.732 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.424 ± 0.025 | 0.669 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1380.000 ± 1147.606 | 1.200 ± 0.447 |
| adwin_only       | stream          | -0.011 ± 0.006 | 4000.000 ± 790.569   | 1.000 ± 0.000 | 0.731 ± 0.004  | 0.742 ± 0.004   | 0.685 ± 0.004 | 0.599 ± 0.003 | 0.671 ± 0.002 | 0.000 ± 0.000 | 0.452 ± 0.289 | 0.027 ± 0.017 | 9280.000 ± 178.885  | 2.400 ± 0.894 |
| adwin_only       | stream_injected | -0.016 ± 0.006 | 4000.000 ± 790.569   | 1.000 ± 0.000 | 0.727 ± 0.003  | 0.742 ± 0.004   | 0.685 ± 0.004 | 0.432 ± 0.023 | 0.670 ± 0.004 | 0.000 ± 0.000 | 0.556 ± 0.000 | 0.038 ± 0.000 | 9520.000 ± 109.545  | 3.600 ± 0.548 |
| driftguard_style | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.742 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.605 ± 0.002 | 0.676 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000       | 0.000 ± 0.000 |
| mmd_only         | stream          | -0.002 ± 0.005 | 9500.000             | 0.200 ± 0.447 | 0.740 ± 0.006  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.604 ± 0.003 | 0.677 ± 0.001 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 40.000 ± 89.443     | 0.200 ± 0.447 |
| mmd_only         | stream_injected | -0.024 ± 0.017 | 9500.000             | 0.200 ± 0.447 | 0.719 ± 0.015  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.459 ± 0.031 | 0.659 ± 0.008 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1000.000 ± 761.577  | 5.000 ± 3.808 |
| periodic_retrain | stream          | nan            | nan                  | nan           | nan            | nan             | 0.654 ± 0.003 | 0.611 ± 0.006 | 0.655 ± 0.006 | nan           | nan           | nan           | 39886.000 ± 0.000   | nan           |
| static           | stream          | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.742 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.605 ± 0.002 | 0.676 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000       | 0.000 ± 0.000 |
| static           | stream_injected | 0.000 ± 0.000  | nan                  | 0.000 ± 0.000 | 0.742 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.319 ± 0.018 | 0.676 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000       | 0.000 ± 0.000 |

## X5: QUIC-version shift

| method    | setting                 | macro_f1      |
|:----------|:------------------------|:--------------|
| adaptquic | b44_test|main_version   | 0.719 ± 0.004 |
| adaptquic | b44_test|other_versions | 0.273 ± 0.023 |
| adaptquic | b45_eval|main_version   | 0.662 ± 0.003 |
| adaptquic | b45_eval|other_versions | 0.276 ± 0.024 |
| adaptquic | b46_eval|main_version   | 0.598 ± 0.003 |
| adaptquic | b46_eval|other_versions | 0.315 ± 0.038 |
| adaptquic | b47_eval|main_version   | 0.654 ± 0.006 |
| adaptquic | b47_eval|other_versions | 0.332 ± 0.019 |
| rf        | b44_test|main_version   | 0.661 ± 0.001 |
| rf        | b44_test|other_versions | 0.262 ± 0.021 |
| rf        | b45_eval|main_version   | 0.572 ± 0.002 |
| rf        | b45_eval|other_versions | 0.185 ± 0.019 |
| rf        | b46_eval|main_version   | 0.526 ± 0.001 |
| rf        | b46_eval|other_versions | 0.176 ± 0.025 |
| rf        | b47_eval|main_version   | 0.565 ± 0.001 |
| rf        | b47_eval|other_versions | 0.166 ± 0.007 |

## X6: CPU latency (1 thread)

| method   | setting     |   decide_median_ms |   embed_median_ms |   median_ms |   p95_ms |   p99_ms |   peak_rss_mb |   pre_median_ms |   size_mb |   throughput_fps |
|:---------|:------------|-------------------:|------------------:|------------:|---------:|---------:|--------------:|----------------:|----------:|-----------------:|
| eager    | batch256    |            nan     |           nan     |     nan     |  nan     |  nan     |        nan    |         nan     |   nan     |         4680.64  |
| eager    | per_flow_b1 |              0.135 |             1.586 |       2.583 |    4.062 |    5.358 |        nan    |           0.893 |   nan     |          342.207 |
| jit      | per_flow_b1 |              0.141 |             1.108 |       2.137 |    3.166 |    3.996 |        nan    |           0.896 |   nan     |          421.884 |
| model    | size        |            nan     |           nan     |     nan     |  nan     |  nan     |       1556.65 |         nan     |     3.661 |          nan     |

## Ablation A1

| method        | setting   | auroc_u30     | f1_5way_k5    | f1_all_k5     |
|:--------------|:----------|:--------------|:--------------|:--------------|
| arcface       | fewshot   | 0.600 ± 0.013 | 0.813 ± 0.007 | 0.539 ± 0.013 |
| cross_entropy | fewshot   | 0.730 ± 0.005 | 0.814 ± 0.008 | 0.536 ± 0.005 |
| random_init   | fewshot   | 0.528 ± 0.012 | 0.493 ± 0.011 | 0.240 ± 0.009 |
| triplet       | fewshot   | 0.571 ± 0.010 | 0.636 ± 0.009 | 0.401 ± 0.009 |

## Ablation A2

| method     | setting   | bwt            | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit        | labels_query      | labels_total        | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:-----------|:----------|:---------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:------------------|:--------------------|:-------------------------|:--------------|:------------------|:---------------|
| adapt_full | stream    | -0.011 ± 0.006 | 0.000 ± 0.000 | 0.731 ± 0.005  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.434 ± 0.018 | 0.668 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 700.000 ± 696.419   | 240.000 ± 89.443  | 940.000 ± 763.544   | 0.000 ± 0.000            | 1.200 ± 0.447 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| adapt_last | stream    | -0.008 ± 0.004 | 0.000 ± 0.000 | 0.734 ± 0.008  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.361 ± 0.013 | 0.668 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2620.000 ± 44.721   | 320.000 ± 109.545 | 2940.000 ± 134.164  | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| adapt_lora | stream    | -0.011 ± 0.006 | 0.000 ± 0.000 | 0.732 ± 0.005  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.427 ± 0.030 | 0.669 ± 0.002 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1080.000 ± 1013.410 | 280.000 ± 178.885 | 1360.000 ± 1132.696 | 0.000 ± 0.000            | 1.400 ± 0.894 | 700.000 ± 273.861 | 1.000 ± 0.000  |

## Ablation A5

| method        | setting   | bwt            | detected      | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit        | labels_query      | labels_total        | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:--------------|:----------|:---------------|:--------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:------------------|:--------------------|:-------------------------|:--------------|:------------------|:---------------|
| query_entropy | M100      | -0.010 ± 0.006 | 0.000 ± 0.000 | 0.732 ± 0.005  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.409 ± 0.012 | 0.667 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2260.000 ± 606.630  | 160.000 ± 54.772  | 2420.000 ± 589.067  | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_entropy | M200      | -0.010 ± 0.005 | 0.000 ± 0.000 | 0.732 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.425 ± 0.025 | 0.668 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1100.000 ± 1074.709 | 240.000 ± 89.443  | 1340.000 ± 1132.696 | 0.000 ± 0.000            | 1.200 ± 0.447 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_entropy | M25       | -0.008 ± 0.007 | 0.000 ± 0.000 | 0.735 ± 0.007  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.344 ± 0.015 | 0.671 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2620.000 ± 44.721   | 40.000 ± 13.693   | 2660.000 ± 51.841   | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_entropy | M50       | -0.009 ± 0.005 | 0.000 ± 0.000 | 0.734 ± 0.005  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.368 ± 0.014 | 0.669 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2600.000 ± 70.711   | 80.000 ± 27.386   | 2680.000 ± 75.829   | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_random  | M100      | -0.009 ± 0.004 | 0.000 ± 0.000 | 0.733 ± 0.004  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.396 ± 0.017 | 0.669 ± 0.007 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2020.000 ± 867.179  | 160.000 ± 54.772  | 2180.000 ± 834.865  | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_random  | M200      | -0.013 ± 0.007 | 0.000 ± 0.000 | 0.729 ± 0.007  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.433 ± 0.021 | 0.667 ± 0.007 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1640.000 ± 817.313  | 320.000 ± 109.545 | 1960.000 ± 766.812  | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_random  | M25       | -0.008 ± 0.005 | 0.000 ± 0.000 | 0.735 ± 0.006  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.341 ± 0.013 | 0.670 ± 0.005 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2620.000 ± 44.721   | 40.000 ± 13.693   | 2660.000 ± 51.841   | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| query_random  | M50       | -0.010 ± 0.006 | 0.000 ± 0.000 | 0.733 ± 0.006  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.366 ± 0.024 | 0.670 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 2560.000 ± 151.658  | 80.000 ± 27.386   | 2640.000 ± 147.479  | 0.000 ± 0.000            | 1.600 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |

## Ablation A6

| method     | setting    | bwt            | detected      | f1_5way_k5    | f1_server_perturbed   | f1_w44_after   | f1_w44_before   | f1_w45        | f1_w46        | f1_w47        | far_control   | far_per_10k   | far_stable    | labels_audit        | labels_query      | labels_total        | mmd_alarm_rate_control   | n_updates     | w46_delay_flows   | w46_detected   |
|:-----------|:-----------|:---------------|:--------------|:--------------|:----------------------|:---------------|:----------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------|:--------------------|:------------------|:--------------------|:-------------------------|:--------------|:------------------|:---------------|
| jitter_off | robustness | nan            | nan           | 0.820 ± 0.005 | 0.734 ± 0.007         | nan            | nan             | 0.682 ± 0.006 | 0.601 ± 0.004 | 0.676 ± 0.006 | nan           | nan           | nan           | nan                 | nan               | nan                 | nan                      | nan           | nan               | nan            |
| jitter_on  | robustness | nan            | nan           | 0.823 ± 0.011 | 0.736 ± 0.003         | nan            | nan             | 0.684 ± 0.001 | 0.605 ± 0.002 | 0.676 ± 0.002 | nan           | nan           | nan           | nan                 | nan               | nan                 | nan                      | nan           | nan               | nan            |
| lora_r2    | stream     | -0.010 ± 0.004 | 0.000 ± 0.000 | nan           | nan                   | 0.732 ± 0.006  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.419 ± 0.015 | 0.668 ± 0.003 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1500.000 ± 1210.372 | 280.000 ± 109.545 | 1780.000 ± 1211.198 | 0.000 ± 0.000            | 1.400 ± 0.548 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| lora_r4    | stream     | -0.011 ± 0.007 | 0.000 ± 0.000 | nan           | nan                   | 0.731 ± 0.006  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.425 ± 0.025 | 0.668 ± 0.004 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1120.000 ± 1100.909 | 280.000 ± 178.885 | 1400.000 ± 1216.553 | 0.000 ± 0.000            | 1.400 ± 0.894 | 700.000 ± 273.861 | 1.000 ± 0.000  |
| lora_r8    | stream     | -0.014 ± 0.007 | 0.000 ± 0.000 | nan           | nan                   | 0.728 ± 0.009  | 0.742 ± 0.004   | 0.684 ± 0.001 | 0.448 ± 0.026 | 0.663 ± 0.006 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 | 660.000 ± 709.225   | 320.000 ± 178.885 | 980.000 ± 846.759   | 0.000 ± 0.000            | 1.600 ± 0.894 | 700.000 ± 273.861 | 1.000 ± 0.000  |

## Significance tests (paired over seeds, Holm-corrected within experiment)

| exp       | comparison                          | setting         | metric              |   n |   mean_diff |      ci_lo |      ci_hi |   cohen_d | test     |      p |   p_holm | significant_holm   |
|:----------|:------------------------------------|:----------------|:--------------------|----:|------------:|-----------:|-----------:|----------:|:---------|-------:|---------:|:-------------------|
| x1        | rf vs 0                             | gap             | f1_gap              |   5 |      0.0715 |     0.0698 |     0.0734 |   29.406  | paired t | 0      |   0      | True               |
| x1        | adaptquic vs 0                      | gap             | f1_gap              |   5 |      0.0506 |     0.0491 |     0.052  |   26.6886 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_raw           | 5way_k1         | macro_f1            |   5 |      0.3224 |     0.3109 |     0.3345 |   20.1277 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k1         | macro_f1            |   5 |      0.0545 |     0.0426 |     0.0649 |    3.9145 | paired t | 0.0009 |   0.0169 | True               |
| x2        | adaptquic vs ce_proto               | 5way_k1         | macro_f1            |   5 |      0.0046 |    -0.0043 |     0.0116 |    0.4393 | paired t | 0.3816 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k1         | macro_f1            |   5 |      0.2779 |     0.2657 |     0.2874 |   19.7135 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs finetune_full          | 5way_k1         | macro_f1            |   5 |      0.0193 |     0.0052 |     0.0326 |    1.0929 | paired t | 0.0709 |   0.7093 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k3         | macro_f1            |   5 |      0.3044 |     0.2943 |     0.3144 |   23.5983 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k3         | macro_f1            |   5 |      0.0304 |     0.0264 |     0.0354 |    5.3965 | paired t | 0.0003 |   0.0054 | True               |
| x2        | adaptquic vs ce_proto               | 5way_k3         | macro_f1            |   5 |      0.0114 |     0.0079 |     0.015  |    2.4846 | paired t | 0.0051 |   0.0873 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k3         | macro_f1            |   5 |      0.2173 |     0.2124 |     0.2237 |   30.2799 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full          | 5way_k3         | macro_f1            |   5 |      0.0234 |     0.012  |     0.0379 |    1.3925 | paired t | 0.0357 |   0.5004 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k5         | macro_f1            |   5 |      0.286  |     0.2769 |     0.2947 |   24.2112 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k5         | macro_f1            |   5 |      0.0293 |     0.0197 |     0.0394 |    2.1805 | paired t | 0.0082 |   0.1228 | False              |
| x2        | adaptquic vs ce_proto               | 5way_k5         | macro_f1            |   5 |      0.0079 |     0.0024 |     0.0125 |    1.1922 | paired t | 0.056  |   0.6165 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k5         | macro_f1            |   5 |      0.1861 |     0.1794 |     0.1932 |   20.9804 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full          | 5way_k5         | macro_f1            |   5 |     -0.0082 |    -0.0125 |    -0.0039 |   -1.3801 | paired t | 0.0367 |   0.5004 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k10        | macro_f1            |   5 |      0.2538 |     0.2525 |     0.255  |  146.807  | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k10        | macro_f1            |   5 |      0.0306 |     0.0261 |     0.0352 |    5.2728 | paired t | 0.0003 |   0.0056 | True               |
| x2        | adaptquic vs ce_proto               | 5way_k10        | macro_f1            |   5 |      0.01   |     0.0047 |     0.0155 |    1.3561 | paired t | 0.0387 |   0.5004 | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k10        | macro_f1            |   5 |      0.1438 |     0.1394 |     0.1481 |   26.2367 | paired t | 0      |   0      | True               |
| x2        | adaptquic vs finetune_full          | 5way_k10        | macro_f1            |   5 |     -0.0054 |    -0.0099 |    -0.0021 |   -1.0476 | paired t | 0.0792 |   0.7125 | False              |
| x2        | adaptquic vs protonet_raw           | 5way_k15        | macro_f1            |   5 |      0.2443 |     0.2354 |     0.2532 |   21.354  | paired t | 0      |   0      | True               |
| x2        | adaptquic vs protonet_mlp           | 5way_k15        | macro_f1            |   5 |      0.0296 |     0.0199 |     0.0393 |    2.3134 | paired t | 0.0066 |   0.1062 | False              |
| x2        | adaptquic vs ce_proto               | 5way_k15        | macro_f1            |   5 |      0.0061 |    -0.0004 |     0.0112 |    0.8177 | paired t | 0.1415 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | 5way_k15        | macro_f1            |   5 |      0.1224 |     0.1128 |     0.1332 |    9.3279 | paired t | 0      |   0.0007 | True               |
| x2        | adaptquic vs finetune_full          | 5way_k15        | macro_f1            |   5 |     -0.0196 |    -0.0374 |    -0.0017 |   -0.8381 | paired t | 0.1342 |   1      | False              |
| x2        | adaptquic vs protonet_raw           | all_k1          | macro_f1            |   5 |      0.2077 |     0.1999 |     0.2167 |   19.0347 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto               | all_k1          | macro_f1            |   5 |     -0.0018 |    -0.012  |     0.0046 |   -0.1561 | Wilcoxon | 0.8125 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k1          | macro_f1            |   5 |      0.1791 |     0.1686 |     0.1894 |   12.9992 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs protonet_raw           | all_k3          | macro_f1            |   5 |      0.2307 |     0.2204 |     0.2405 |   18.0619 | paired t | 0      |   0.0001 | True               |
| x2        | adaptquic vs ce_proto               | all_k3          | macro_f1            |   5 |      0.0059 |    -0.0033 |     0.016  |    0.4764 | paired t | 0.3468 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k3          | macro_f1            |   5 |      0.1642 |     0.1524 |     0.1732 |   12.7663 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs protonet_raw           | all_k5          | macro_f1            |   5 |      0.232  |     0.2178 |     0.2428 |   14.6162 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs ce_proto               | all_k5          | macro_f1            |   5 |      0.0117 |     0.0012 |     0.0222 |    0.865  | paired t | 0.1252 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k5          | macro_f1            |   5 |      0.1394 |     0.1264 |     0.1529 |    8.0229 | paired t | 0.0001 |   0.0013 | True               |
| x2        | adaptquic vs protonet_raw           | all_k10         | macro_f1            |   5 |      0.2335 |     0.2187 |     0.2469 |   13.0621 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs ce_proto               | all_k10         | macro_f1            |   5 |      0.0069 |    -0.0019 |     0.0158 |    0.6137 | paired t | 0.2419 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k10         | macro_f1            |   5 |      0.1081 |     0.0984 |     0.1215 |    7.1591 | paired t | 0.0001 |   0.002  | True               |
| x2        | adaptquic vs protonet_raw           | all_k15         | macro_f1            |   5 |      0.2249 |     0.2118 |     0.238  |   13.3795 | paired t | 0      |   0.0002 | True               |
| x2        | adaptquic vs ce_proto               | all_k15         | macro_f1            |   5 |      0.0103 |    -0.0008 |     0.0217 |    0.6994 | paired t | 0.1929 |   1      | False              |
| x2        | adaptquic vs triplet_proto_cdtf_stp | all_k15         | macro_f1            |   5 |      0.0927 |     0.0802 |     0.1045 |    5.5745 | paired t | 0.0002 |   0.005  | True               |
| x3        | adaptquic_gate vs msp               | indist_u10      | auroc               |   5 |     -0.0048 |    -0.0078 |    -0.0014 |   -1.1968 | paired t | 0.0555 |   0.6654 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u10      | auroc               |   5 |     -0.0176 |    -0.0258 |    -0.0085 |   -1.6105 | paired t | 0.0227 |   0.341  | False              |
| x3        | adaptquic_gate vs msp               | indist_u20      | auroc               |   5 |     -0.006  |    -0.0084 |    -0.0034 |   -1.8706 | paired t | 0.0139 |   0.2777 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u20      | auroc               |   5 |     -0.0194 |    -0.0247 |    -0.0131 |   -2.6838 | paired t | 0.0039 |   0.1009 | False              |
| x3        | adaptquic_gate vs msp               | indist_u30      | auroc               |   5 |     -0.0067 |    -0.0102 |    -0.0032 |   -1.5364 | paired t | 0.0264 |   0.3432 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u30      | auroc               |   5 |     -0.0198 |    -0.0247 |    -0.0146 |   -3.0515 | paired t | 0.0024 |   0.0675 | False              |
| x3        | adaptquic_gate vs msp               | indist_u40      | auroc               |   5 |     -0.0072 |    -0.0106 |    -0.0041 |   -1.7265 | paired t | 0.0181 |   0.3083 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u40      | auroc               |   5 |     -0.0192 |    -0.0246 |    -0.0143 |   -2.9319 | paired t | 0.0028 |   0.0756 | False              |
| x3        | adaptquic_gate vs msp               | indist_u50      | auroc               |   5 |     -0.0075 |    -0.0113 |    -0.0043 |   -1.6774 | paired t | 0.0199 |   0.3189 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u50      | auroc               |   5 |     -0.0211 |    -0.026  |    -0.016  |   -3.2962 | paired t | 0.0018 |   0.0524 | False              |
| x3        | adaptquic_gate vs msp               | temporal_u10    | auroc               |   5 |      0.0026 |     0.0005 |     0.0055 |    0.7995 | paired t | 0.1483 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u10    | auroc               |   5 |     -0.0614 |    -0.0679 |    -0.055  |   -7.1008 | paired t | 0.0001 |   0.0029 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u20    | auroc               |   5 |      0.0015 |    -0.0037 |     0.0059 |    0.241  | paired t | 0.6185 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u20    | auroc               |   5 |     -0.0633 |    -0.0675 |    -0.0592 |  -11.6126 | paired t | 0      |   0.0005 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u30    | auroc               |   5 |      0.003  |    -0.0022 |     0.0083 |    0.4467 | paired t | 0.3744 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u30    | auroc               |   5 |     -0.062  |    -0.0671 |    -0.0569 |   -9.3772 | paired t | 0      |   0.001  | True               |
| x3        | adaptquic_gate vs msp               | temporal_u40    | auroc               |   5 |      0.0022 |    -0.0028 |     0.0077 |    0.3467 | paired t | 0.4815 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u40    | auroc               |   5 |     -0.0646 |    -0.0682 |    -0.0604 |  -13.4569 | paired t | 0      |   0.0003 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u50    | auroc               |   5 |      0.003  |    -0.0031 |     0.0097 |    0.3662 | paired t | 0.4588 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u50    | auroc               |   5 |     -0.0609 |    -0.0655 |    -0.0555 |   -9.8585 | paired t | 0      |   0.0009 | True               |
| x3        | adaptquic_gate vs msp               | indist_u10      | fpr95               |   5 |     -0.0034 |    -0.0186 |     0.0095 |   -0.1993 | paired t | 0.679  |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u10      | fpr95               |   5 |      0.0132 |    -0.0064 |     0.0325 |    0.5214 | paired t | 0.3084 |   1      | False              |
| x3        | adaptquic_gate vs msp               | indist_u20      | fpr95               |   5 |      0.0065 |     0.0002 |     0.0117 |    0.9178 | paired t | 0.1094 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u20      | fpr95               |   5 |      0.0208 |     0.0143 |     0.029  |    2.2463 | paired t | 0.0074 |   0.1695 | False              |
| x3        | adaptquic_gate vs msp               | indist_u30      | fpr95               |   5 |      0.0046 |    -0.006  |     0.0124 |    0.3865 | paired t | 0.4362 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u30      | fpr95               |   5 |      0.0222 |     0.0128 |     0.0315 |    1.8172 | paired t | 0.0153 |   0.2908 | False              |
| x3        | adaptquic_gate vs msp               | indist_u40      | fpr95               |   5 |      0.0054 |    -0.0009 |     0.0118 |    0.6502 | paired t | 0.2196 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u40      | fpr95               |   5 |      0.0221 |     0.0123 |     0.0344 |    1.5854 | paired t | 0.0239 |   0.341  | False              |
| x3        | adaptquic_gate vs msp               | indist_u50      | fpr95               |   5 |      0.0053 |    -0.0022 |     0.0127 |    0.5571 | paired t | 0.2809 |   1      | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | indist_u50      | fpr95               |   5 |      0.0229 |     0.014  |     0.0329 |    1.8992 | paired t | 0.0132 |   0.277  | False              |
| x3        | adaptquic_gate vs msp               | temporal_u10    | fpr95               |   5 |      0.0154 |     0.01   |     0.0213 |    2.1589 | paired t | 0.0085 |   0.1865 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u10    | fpr95               |   5 |      0.0689 |     0.0618 |     0.0761 |    7.4638 | paired t | 0.0001 |   0.0024 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u20    | fpr95               |   5 |      0.0167 |     0.0125 |     0.0228 |    2.528  | paired t | 0.0048 |   0.1206 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u20    | fpr95               |   5 |      0.0693 |     0.0648 |     0.0742 |   12.0507 | paired t | 0      |   0.0004 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u30    | fpr95               |   5 |      0.016  |     0.0123 |     0.0191 |    3.7566 | paired t | 0.0011 |   0.033  | True               |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u30    | fpr95               |   5 |      0.067  |     0.0626 |     0.0734 |    9.418  | paired t | 0      |   0.001  | True               |
| x3        | adaptquic_gate vs msp               | temporal_u40    | fpr95               |   5 |      0.0139 |     0.0095 |     0.0179 |    2.4846 | paired t | 0.0051 |   0.1233 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u40    | fpr95               |   5 |      0.0705 |     0.0668 |     0.075  |   14.5484 | paired t | 0      |   0.0002 | True               |
| x3        | adaptquic_gate vs msp               | temporal_u50    | fpr95               |   5 |      0.0123 |     0.0066 |     0.0176 |    1.7862 | paired t | 0.0162 |   0.2918 | False              |
| x3        | adaptquic_gate vs knn_dist_ce       | temporal_u50    | fpr95               |   5 |      0.0675 |     0.0654 |     0.0699 |   23.0538 | paired t | 0      |   0      | True               |
| x4        | adaptquic vs static                 | stream          | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w45              |   5 |     -0      |    -0.0001 |     0      |   -0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | f1_w45              |   5 |     -0.0014 |    -0.0042 |     0.0012 |   -0.3834 | paired t | 0.4396 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | f1_w46              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w46              |   5 |      0.0008 |     0      |     0.0023 |    0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | f1_w46              |   5 |      0.0053 |     0.0033 |     0.0072 |    2.0754 | paired t | 0.0097 |   0.2724 | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w46              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | f1_w47              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w47              |   5 |     -0.0007 |    -0.0022 |     0      |   -0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | f1_w47              |   5 |      0.0056 |     0.0035 |     0.0077 |    2.0615 | paired t | 0.01   |   0.2724 | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w47              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | f1_w44_after        |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | f1_w44_after        |   5 |      0.0021 |     0      |     0.0063 |    0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | f1_w44_after        |   5 |      0.0111 |     0.0067 |     0.016  |    1.9225 | paired t | 0.0127 |   0.3291 | False              |
| x4        | adaptquic vs driftguard_style       | stream          | f1_w44_after        |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | labels_total        |   5 |     20      |     0      |    60      |    0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | labels_total        |   5 |    -20      |   -60      |     0      |   -0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | labels_total        |   5 |  -9260      | -9440      | -9140      |  -47.5028 | Wilcoxon | 0.0625 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | labels_total        |   5 |     20      |     0      |    60      |    0.4472 | Wilcoxon | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | far_stable          |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | far_stable          |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | far_stable          |   5 |     -0.0269 |    -0.0423 |    -0.0192 |   -1.5652 | Wilcoxon | 0.0625 |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | far_stable          |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs mmd_only               | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs adwin_only             | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs driftguard_style       | stream          | far_control         |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| x4        | adaptquic vs static                 | stream_injected | f1_w46              |   5 |      0.1059 |     0.0912 |     0.1232 |    4.7589 | paired t | 0.0004 |   0.0128 | True               |
| a1        | arcface vs cross_entropy            | fewshot         | f1_5way_k5          |   5 |     -0.0005 |    -0.0087 |     0.007  |   -0.0503 | paired t | 0.9158 |   1      | False              |
| a1        | arcface vs triplet                  | fewshot         | f1_5way_k5          |   5 |      0.1774 |     0.1656 |     0.1875 |   12.4946 | paired t | 0      |   0.0001 | True               |
| a1        | arcface vs random_init              | fewshot         | f1_5way_k5          |   5 |      0.3208 |     0.3152 |     0.3269 |   41.9412 | Wilcoxon | 0.0625 |   0.3125 | False              |
| a1        | arcface vs cross_entropy            | fewshot         | f1_all_k5           |   5 |      0.0039 |    -0.007  |     0.0121 |    0.3029 | paired t | 0.5353 |   1      | False              |
| a1        | arcface vs triplet                  | fewshot         | f1_all_k5           |   5 |      0.1385 |     0.1272 |     0.15   |    9.3164 | paired t | 0      |   0.0003 | True               |
| a1        | arcface vs random_init              | fewshot         | f1_all_k5           |   5 |      0.2998 |     0.2862 |     0.3134 |   16.8552 | Wilcoxon | 0.0625 |   0.3125 | False              |
| a1        | arcface vs cross_entropy            | fewshot         | auroc_u30           |   5 |     -0.1299 |    -0.1396 |    -0.1232 |  -11.1631 | Wilcoxon | 0.0625 |   0.3125 | False              |
| a1        | arcface vs triplet                  | fewshot         | auroc_u30           |   5 |      0.0292 |     0.0168 |     0.041  |    1.8681 | paired t | 0.0139 |   0.0837 | False              |
| a1        | arcface vs random_init              | fewshot         | auroc_u30           |   5 |      0.0715 |     0.0573 |     0.0851 |    3.8427 | paired t | 0.001  |   0.0071 | True               |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w46              |   5 |     -0.0067 |    -0.0177 |     0.0066 |   -0.4283 | paired t | 0.3925 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w46              |   5 |      0.0663 |     0.0498 |     0.0887 |    2.5554 | paired t | 0.0046 |   0.0371 | True               |
| a2        | adapt_lora vs adapt_full            | stream          | f1_w47              |   5 |      0.0006 |    -0.0011 |     0.0028 |    0.2372 | paired t | 0.6239 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | f1_w47              |   5 |      0.0012 |    -0.0023 |     0.0042 |    0.2736 | paired t | 0.5737 |   1      | False              |
| a2        | adapt_lora vs adapt_full            | stream          | bwt                 |   5 |      0.0006 |    -0.0016 |     0.0026 |    0.206  | paired t | 0.6691 |   1      | False              |
| a2        | adapt_lora vs adapt_last            | stream          | bwt                 |   5 |     -0.0024 |    -0.0092 |     0.005  |   -0.2706 | paired t | 0.5778 |   1      | False              |
| a5        | query_entropy vs query_random       | M25             | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a5        | query_entropy vs query_random       | M25             | f1_w46              |   5 |      0.0032 |    -0.0132 |     0.021  |    0.153  | paired t | 0.7495 |   1      | False              |
| a5        | query_entropy vs query_random       | M50             | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a5        | query_entropy vs query_random       | M50             | f1_w46              |   5 |      0.0025 |    -0.0072 |     0.0132 |    0.1873 | paired t | 0.6969 |   1      | False              |
| a5        | query_entropy vs query_random       | M100            | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a5        | query_entropy vs query_random       | M100            | f1_w46              |   5 |      0.0124 |     0.0018 |     0.0216 |    0.9374 | paired t | 0.1041 |   0.8328 | False              |
| a5        | query_entropy vs query_random       | M200            | f1_w45              |   5 |      0      |     0      |     0      |  nan      | nan      | 1      |   1      | False              |
| a5        | query_entropy vs query_random       | M200            | f1_w46              |   5 |     -0.008  |    -0.0245 |     0.0081 |   -0.3812 | paired t | 0.442  |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w45              |   5 |      0.0021 |    -0.002  |     0.0065 |    0.3602 | paired t | 0.4657 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w46              |   5 |      0.0037 |    -0.0007 |     0.0081 |    0.6456 | paired t | 0.2223 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_w47              |   5 |      0.0006 |    -0.0044 |     0.0063 |    0.0919 | paired t | 0.8473 |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_server_perturbed |   5 |      0.002  |    -0.0053 |     0.009  |    0.2033 | paired t | 0.673  |   1      | False              |
| a6        | jitter_on vs jitter_off             | robustness      | f1_5way_k5          |   5 |      0.0033 |    -0.0079 |     0.0124 |    0.2488 | paired t | 0.6076 |   1      | False              |
| baselines | adaptquic_proto vs rf               | b44_test        | macro_f1            |   5 |      0.0673 |     0.0632 |     0.0714 |   12.2954 | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs mlp              | b44_test        | macro_f1            |   5 |      0.0673 |     0.0617 |     0.0722 |    9.2034 | paired t | 0      |   0.0003 | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b44_test        | macro_f1            |   5 |      0.2182 |     0.2139 |     0.2242 |   33.7192 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce        | b44_test        | macro_f1            |   5 |     -0.0152 |    -0.019  |    -0.0118 |   -3.3035 | paired t | 0.0018 |   0.009  | True               |
| baselines | adaptquic_proto vs arcface_knn_e2   | b44_test        | macro_f1            |   5 |      0.0008 |    -0.0024 |     0.0038 |    0.2125 | paired t | 0.6594 |   0.6594 | False              |
| baselines | adaptquic_proto vs rf               | b45_eval        | macro_f1            |   5 |      0.0916 |     0.09   |     0.0934 |   39.7998 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp              | b45_eval        | macro_f1            |   5 |      0.0701 |     0.0682 |     0.072  |   28.2519 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b45_eval        | macro_f1            |   5 |      0.2173 |     0.2143 |     0.2211 |   47.8317 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce        | b45_eval        | macro_f1            |   5 |     -0.0038 |    -0.0049 |    -0.0027 |   -2.5098 | paired t | 0.005  |   0.0198 | True               |
| baselines | adaptquic_proto vs arcface_knn_e2   | b45_eval        | macro_f1            |   5 |      0.0098 |     0.0087 |     0.0108 |    6.8532 | paired t | 0.0001 |   0.0007 | True               |
| baselines | adaptquic_proto vs rf               | b46_eval        | macro_f1            |   5 |      0.0764 |     0.0746 |     0.0782 |   32.4847 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp              | b46_eval        | macro_f1            |   5 |      0.0653 |     0.0624 |     0.0693 |   13.826  | paired t | 0      |   0.0001 | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b46_eval        | macro_f1            |   5 |      0.1777 |     0.1728 |     0.183  |   26.5921 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce        | b46_eval        | macro_f1            |   5 |     -0.0024 |    -0.0048 |     0      |   -0.7587 | paired t | 0.165  |   0.4517 | False              |
| baselines | adaptquic_proto vs arcface_knn_e2   | b46_eval        | macro_f1            |   5 |      0.008  |     0.0072 |     0.0088 |    6.9745 | paired t | 0.0001 |   0.0007 | True               |
| baselines | adaptquic_proto vs rf               | b47_eval        | macro_f1            |   5 |      0.0948 |     0.0939 |     0.0955 |   93.2347 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs mlp              | b47_eval        | macro_f1            |   5 |      0.0708 |     0.0681 |     0.0741 |   19.1452 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs cnn1d_e9         | b47_eval        | macro_f1            |   5 |      0.2177 |     0.2122 |     0.2238 |   29.3443 | paired t | 0      |   0      | True               |
| baselines | adaptquic_proto vs resnet_ce        | b47_eval        | macro_f1            |   5 |     -0.0037 |    -0.0068 |     0.0008 |   -0.7938 | paired t | 0.1506 |   0.4517 | False              |
| baselines | adaptquic_proto vs arcface_knn_e2   | b47_eval        | macro_f1            |   5 |      0.0087 |     0.0079 |     0.0095 |    8.1565 | paired t | 0.0001 |   0.0004 | True               |
| a3        | gate_on vs gate_off                 | indist_u10      | openset_f1          |   5 |      0.0062 |     0.0054 |     0.0068 |    6.7263 | paired t | 0.0001 |   0.0001 | True               |
| a3        | gate_on vs gate_off                 | indist_u30      | openset_f1          |   5 |      0.0098 |     0.0093 |     0.0103 |   14.1073 | paired t | 0      |   0      | True               |
| a3        | gate_on vs gate_off                 | indist_u50      | openset_f1          |   5 |      0.012  |     0.0116 |     0.0125 |   17.5209 | paired t | 0      |   0      | True               |

## Phase 2 targets

| target                                                            | value                         | met   |
|:------------------------------------------------------------------|:------------------------------|:------|
| T1 few-shot within 5 pts of supervised upper bound (22-way, K=15) | 0.586 vs 0.763 (gap 17.8 pts) | False |
| T2a macro-F1 on W45 within 5 pts of W44 baseline after adaptation | 0.684 vs 0.742                | False |
| T2b false-alarm rate < 5% on stable weeks (and W44 control)       | stable 0.000 / control 0.000  | True  |
| T3 median per-flow latency <= 5 ms (1 CPU thread)                 | 2.58 ms (p95 4.06)            | True  |

## Comparison with existing research (not like-for-like; see caveats)

| paper                                   | reported                                                 | ours                                                   | caveat                                                     |
|:----------------------------------------|:---------------------------------------------------------|:-------------------------------------------------------|:-----------------------------------------------------------|
| E2 Universal Embedding (Luxemburk 2025) | 94.83% acc., unseen domains (SNI), 33.7M flows           | closed-set b44_test: acc 0.769, F1 0.742               | different task (domain recognition), data scale, class set |
| E4 Taming Volatility (Jozsa 2025)       | 95.2% macro-F1 (federated, 7 classes); 97.5% centralised | our MLP baseline, b44_test: F1 0.675                   | 7 service classes, 2 weeks, federated                      |
| E5 CL-MetaFlow (Li 2025)                | 0.620 macro-F1, 5-way 5-shot                             | AdaptQUIC 5-way 5-shot (novel QUIC services): F1 0.820 | VPN/Tor TCP data, not QUIC; different classes              |
| E9 Pettorru (2025)                      | 91.55% acc., compact CNN, 5 classes                      | our E9-style CNN, b44_test: acc 0.584                  | UC Davis QUIC, 5 Google services, random split             |
