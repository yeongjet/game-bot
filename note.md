# Conda
conda create -n yolo python=3.11
conda activate yolo

# sglang
pip install --upgrade pip
pip install uv
uv pip install "sglang[all]>=0.4.6.post4"

# Yolo
yolo detect train data=data.yaml model=yolo11n.pt imgsz=1440

yolo predict model=C:\Users\yeongjet\Downloads\lingbocheng\runs\detect\train\weights\best.pt source=a.png

pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128


del C:\Users\yeongjet\anaconda3\envs\mhxy-game-tool\Library\bin\libiomp5md.dll

yolo detect train data=data.yaml model=yolo11n.pt

yolo predict model=C:\Users\yeongjet\Downloads\yolo_detection\runs\detect\train3\weights\best.pt source=a.png

python GOT/demo/run_ocr_2.0.py  --model-name  stepfun-ai/GOT-OCR2_0  --image-file  c.png  --type ocr

# 带宽计算
带宽计算公式：比特率大小*摄像机路数=网络带宽最低数。一般情况下，监控点的带宽时要求下行的最小限度带宽。

那么作为高清视频传输的4K信号，网络带宽应达到多少才能满足需求呢？4K信号常见的分辨率有两种，分别是3840 * 2160和4096 * 2160 (电影院4K影片规格)。我们以传输3840 * 2160@30Hz分辨率为例，其需要的视频带宽计算如下：3840 * 2160 * 8* 3 *3 0=5.97Gbps。

但该计算结果为理论值，实际传输效率可能只会达到80%，所以要稳定传输4K 30Hz的信号，其接口带宽大概需要5.97/0.8=7.4Gbps。