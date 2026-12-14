"""Figures for the paper. Every number below is copied from the final notebook run (smart_baby_monitor.ipynb, run 20261210_075451)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

B, O, A = '#257de0', '#f47230', '#00b894'      # categorical slots 1-3 (validated palette)
TXT, SUB, GRID = '#191919', '#666666', '#e3e3e3'
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.edgecolor': SUB, 'axes.labelcolor': TXT,
                     'xtick.color': SUB, 'ytick.color': SUB, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': .6, 'axes.axisbelow': True,
                     'legend.frameon': False, 'pdf.fonttype': 42})
W = 3.33  # single ACM column width in inches

def save(fig, name):
    fig.savefig(f'figures/{name}.pdf', bbox_inches='tight', pad_inches=.02); plt.close(fig)

def bars(ax, groups, series, colors, hatches, labels, ylabel):
    n = len(series); w = .8 / n; x = np.arange(len(groups))
    for i, (vals, c, h, lab) in enumerate(zip(series, colors, hatches, labels)):
        ax.bar(x + (i - (n - 1) / 2) * w, vals, w * .92, color=c, hatch=h, edgecolor='white', linewidth=.4, label=lab)
    ax.set_xticks(x, groups, fontsize=6.5); ax.set_ylim(0, 105); ax.set_ylabel(ylabel); ax.grid(axis='x', visible=False)

# Fig 2: per-class test accuracy, raw scores vs bias-corrected vs original text prompt (LLaVA-1.5-7B, 4-bit)
cls = ['Sleeping\n(n=12)', 'Awake\n(n=17)', 'Playing\n(n=12)', 'Crying\n(n=12)', 'Overall\n(n=53)']
raw = [100, 0, 50, 0, 34.0]; cal = [100, 47.1, 100, 100, 83.0]; txt = [100, 58.8, 100, 100, 86.8]
fig, ax = plt.subplots(figsize=(W, 1.95))
bars(ax, cls, [raw, cal, txt], ['#b9b9b9', B, O], ['', '', '////'],
     ['Raw label scores', 'Bias-corrected scores', 'Original text prompt'], 'Test accuracy (%)')
ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.22), ncol=3, fontsize=6.5, handlelength=1.2, columnspacing=.8)
save(fig, 'fig_bias')

# Fig 3: test accuracy with 95% bootstrap CI
m = [('LLaVA-7B, original prompt (text)', 86.8, 77.4, 94.3), ('LLaVA-7B, definitions prompt (text)', 67.9, 56.6, 79.2),
     ('LLaVA-7B 4-bit, raw scores', 34.0, 20.8, 47.2), ('LLaVA-7B 4-bit, bias-corrected', 83.0, 71.7, 92.5),
     ('LLaVA-7B 8-bit, bias-corrected', 84.9, 75.5, 94.3), ('Qwen2-VL-2B 4-bit, bias-corrected', 86.8, 77.4, 96.2),
     ('CLIP ViT-B/32, bias-corrected', 77.4, 66.0, 88.7)]
fig, ax = plt.subplots(figsize=(W, 2.0))
for i, (n, a, lo, hi) in enumerate(m):
    c = O if 'raw' in n else B
    ax.plot([lo, hi], [i, i], color=c, lw=1.6, solid_capstyle='round')
    ax.plot(a, i, 'o', color=c, ms=5, mec='white', mew=.8)
    ax.text(hi + 1.5, i, f'{a:.1f}', va='center', fontsize=6.5, color=TXT)
ax.set_yticks(range(len(m)), [x[0] for x in m], fontsize=6.5); ax.invert_yaxis()
ax.set_xlim(0, 108); ax.set_xlabel('Test accuracy (%), 95% bootstrap CI'); ax.grid(axis='y', visible=False)
save(fig, 'fig_ci')

# Fig 4: accuracy vs peak GPU memory (log), bias-corrected scoring
pts = [('LLaVA-7B 4-bit', 4677, 83.0, .96), ('LLaVA-7B 8-bit', 7439, 84.9, .71),
       ('Qwen2-VL-2B 4-bit', 1685, 86.8, .62), ('CLIP ViT-B/32 fp16', 309, 77.4, .12)]
fig, ax = plt.subplots(figsize=(W, 1.9))
for (n, mem, acc, s), c, mk in zip(pts, [B, B, O, A], ['o', 's', 'D', '^']):
    ax.plot(mem, acc, mk, color=c, ms=7, mec='white', mew=.8)
    off = {'LLaVA-7B 4-bit': (1.0, -3.2, 'center'), 'LLaVA-7B 8-bit': (1.0, 3.0, 'center'),
           'Qwen2-VL-2B 4-bit': (0.82, 2.6, 'right'), 'CLIP ViT-B/32 fp16': (1.15, 0, 'left')}[n]
    ax.text(mem * off[0], acc + off[1], f'{n}\n{s:.2f} s/img', fontsize=6, ha=off[2], va='center', color=TXT)
ax.set_xscale('log'); ax.set_xlim(180, 14000); ax.set_ylim(70, 93)
ax.set_xlabel('Peak allocated GPU memory (MiB, log scale)'); ax.set_ylabel('Test accuracy (%)')
save(fig, 'fig_tradeoff')

# Fig 5: robustness
cond = ['Original', 'Dark', 'Blur', 'Gray', 'Crop', 'Occluded']
overall = [83.0, 79.2, 81.1, 81.1, 79.2, 75.5]; crying = [100, 100, 100, 100, 91.7, 100]; playing = [100, 100, 100, 100, 91.7, 66.7]
fig, ax = plt.subplots(figsize=(W, 1.85))
bars(ax, cond, [overall, crying, playing], [B, O, A], ['', '////', '....'], ['Overall', 'Crying', 'Playing'], 'Test accuracy (%)')
ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.2), ncol=3, fontsize=6.5)
save(fig, 'fig_robust')

# Fig 6: video per class, frame vs clip accuracy
vc = ['Sleeping\n(14)', 'Awake\n(14)', 'Playing\n(16)', 'Crying\n(12)', 'All\n(56)']
frame = [94.6, 57.6, 83.4, 78.0, 78.6]; clip = [100, 78.6, 87.5, 91.7, 89.3]
fig, ax = plt.subplots(figsize=(W, 1.8))
bars(ax, vc, [frame, clip], [B, O], ['', '////'], ['Per smoothed frame', 'Per clip (majority vote)'], 'Accuracy (%)')
ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.2), ncol=2, fontsize=6.5)
save(fig, 'fig_video')
print('ok')
