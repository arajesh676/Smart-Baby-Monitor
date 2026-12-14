# Results of the final run (20261210_075451)

Copy these CSV files from Google Drive `baby_monitor/experiments_complete/20261210_075451/` into this folder:

- `baseline_comparison_4classes.csv`: original prompt / definitions prompt / raw scores / bias-corrected (LLaVA 4-bit)
- `llava_calibration.json`: bias vector b
- `confidence_threshold.json`, `confidence_dev_curve.csv`, `confidence_test.csv`: unsure option
- `alert_summary.csv`, `alert_log.csv`: image cry alerts
- `robustness_summary.csv`: dark / blur / grayscale / crop / occlusion
- `model_benchmark.csv`, `benchmark_failures.csv`: LLaVA 4/8/16-bit, Qwen2-VL-2B, CLIP
- `test_accuracy_with_ci.csv`: 95% confidence intervals
- `video_clip_results.csv`, `video_per_class.csv`, `video_timelines_all.csv`: video test set
- `audio_summary.csv`, `audio_esc50_scores.csv`, `audio_threshold.json`: sound model
- `description_review.csv`: generated one-sentence reports
- `environment.json`: GPU and library versions

Do NOT copy image files or anything containing personal data.
