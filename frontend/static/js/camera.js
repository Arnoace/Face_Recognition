// 摄像头相关功能
class CameraManager {
    constructor() {
        this.video = document.getElementById('camera-video');
        this.canvas = document.getElementById('camera-canvas');
        this.stream = null;
        this.isRunning = false;
    }

    async startCamera() {
        try {
            this.stream = await navigator.mediaDevices.getUserMedia({
                video: { facingMode: 'user', width: { ideal: 1280 }, height: { ideal: 720 } },
                audio: false
            });
            
            this.video.srcObject = this.stream;
            this.isRunning = true;
            
            // 等待视频加载
            return new Promise((resolve) => {
                this.video.onloadedmetadata = () => {
                    this.video.play();
                    resolve(true);
                };
            });
        } catch (error) {
            console.error('无法访问摄像头:', error);
            showToast('无法访问摄像头，请检查权限', 'error');
            return false;
        }
    }

    stopCamera() {
        if (this.stream) {
            this.stream.getTracks().forEach(track => track.stop());
            this.isRunning = false;
        }
    }

    captureImage() {
        if (!this.isRunning) return null;

        const ctx = this.canvas.getContext('2d');
        this.canvas.width = this.video.videoWidth;
        this.canvas.height = this.video.videoHeight;
        
        ctx.drawImage(this.video, 0, 0);
        return this.canvas;
    }

    canvasToBlob() {
        return new Promise(resolve => {
            this.canvas.toBlob(resolve, 'image/jpeg', 0.95);
        });
    }
}

// 创建全局摄像头实例
const camera = new CameraManager();

// 摄像头事件处理
document.getElementById('start-camera').addEventListener('click', async () => {
    const success = await camera.startCamera();
    if (success) {
        document.getElementById('start-camera').style.display = 'none';
        document.getElementById('stop-camera').style.display = 'inline-flex';
        document.getElementById('capture-button').style.display = 'inline-flex';
        updateCameraStatus('摄像头已打开');
    }
});

document.getElementById('stop-camera').addEventListener('click', () => {
    camera.stopCamera();
    document.getElementById('start-camera').style.display = 'inline-flex';
    document.getElementById('stop-camera').style.display = 'none';
    document.getElementById('capture-button').style.display = 'none';
    updateCameraStatus('摄像头已关闭');
});

function updateCameraStatus(status) {
    const statusElement = document.querySelector('.camera-status');
    if (statusElement) {
        statusElement.textContent = status;
    }
}

// 拍照功能
document.getElementById('capture-button').addEventListener('click', async () => {
    try {
        const canvas = camera.captureImage();
        if (!canvas) {
            showToast('拍照失败，请重试', 'error');
            return;
        }

        // 进行人脸识别
        const blob = await new Promise(resolve => {
            canvas.toBlob(resolve, 'image/jpeg', 0.95);
        });

        const file = new File([blob], 'capture.jpg', { type: 'image/jpeg' });
        
        showToast('正在识别...', 'info');
        showLoadingIndicator(true);

        try {
            const result = await API.recognizeFace(file);
            
            if (result.success) {
                updateRecognitionResult(result, 'success');
                showToast(`识别成功: ${result.employee_id}`, 'success');
            } else {
                updateRecognitionResult(result, 'error');
                showToast('识别失败，未找到匹配的员工', 'error');
            }
        } catch (error) {
            updateRecognitionResult({ success: false, message: error.message }, 'error');
            showToast('识别出错: ' + error.message, 'error');
        } finally {
            showLoadingIndicator(false);
        }
    } catch (error) {
        console.error('拍照处理失败:', error);
        showToast('处理失败: ' + error.message, 'error');
    }
});

function updateRecognitionResult(result, status) {
    const statusBox = document.getElementById('recognition-status');
    const detailsBox = document.getElementById('recognition-details');

    statusBox.className = 'status-box ' + (status === 'success' ? 'success' : 'error');
    statusBox.textContent = status === 'success' 
        ? `识别结果: 成功 - ${result.employee_id}` 
        : '识别结果: 失败';

    detailsBox.innerHTML = `
        <p>置信度: ${(result.confidence * 100).toFixed(2)}%</p>
        <p>使用模型: ${result.model_used || '未知'}</p>
        <p>${result.message || ''}</p>
    `;
}

// 新增员工拍照功能
document.getElementById('capture-employee-photo').addEventListener('click', async () => {
    if (!camera.isRunning) {
        const success = await camera.startCamera();
        if (!success) return;
    }

    const canvas = camera.captureImage();
    if (!canvas) {
        showToast('拍照失败', 'error');
        return;
    }

    const blob = await new Promise(resolve => {
        canvas.toBlob(resolve, 'image/jpeg', 0.95);
    });

    const file = new File([blob], 'employee-photo.jpg', { type: 'image/jpeg' });
    
    // 设置文件输入
    const fileInput = document.getElementById('employee-photo');
    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    fileInput.files = dataTransfer.files;

    // 显示预览
    displayPhotoPreview(canvas.toDataURL());
    showToast('拍照成功', 'success');
});

function displayPhotoPreview(imageDataUrl) {
    const preview = document.getElementById('photo-preview');
    preview.innerHTML = `<img src="${imageDataUrl}" alt="员工照片预览">`;
}

// 文件选择时显示预览
document.getElementById('employee-photo').addEventListener('change', (event) => {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            displayPhotoPreview(e.target.result);
        };
        reader.readAsDataURL(file);
    }
});

// 导出摄像头管理器
window.CameraManager = CameraManager;
window.camera = camera;
