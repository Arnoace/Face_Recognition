// 全局状态
let currentModel = 'model_3';
let allEmployees = [];
let recognitionResults = {};

// 初始化
document.addEventListener('DOMContentLoaded', async () => {
    console.log('应用初始化中...');
    
    // 检查后端连接
    try {
        const health = await API.healthCheck();
        if (health.status === 'healthy') {
            showToast('系统连接成功', 'success');
        }
    } catch (error) {
        showToast('无法连接到后端服务', 'error');
    }

    // 初始化事件监听
    initializeEventListeners();
    
    // 加载员工列表
    await loadEmployees();
    
    // 设置今天的日期
    document.getElementById('record-date').valueAsDate = new Date();
});

// 事件监听初始化
function initializeEventListeners() {
    // 页面导航
    document.querySelectorAll('.nav-link[data-page]').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            navigateToPage(link.dataset.page);
        });
    });

    // 模型选择
    document.querySelectorAll('.model-selector').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            selectModel(link.dataset.model);
        });
    });

    // 签到签退按钮
    document.getElementById('check-in-btn').addEventListener('click', handleCheckIn);
    document.getElementById('check-out-btn').addEventListener('click', handleCheckOut);

    // 查询考勤记录
    document.getElementById('query-records-btn').addEventListener('click', loadAttendanceRecords);

    // 员工表单
    document.getElementById('submit-employee').addEventListener('click', submitEmployee);
    document.getElementById('clear-employee-form').addEventListener('click', clearEmployeeForm);

    // 对比数据加载
    document.getElementById('load-comparison-btn').addEventListener('click', loadComparisonData);
}

// 页面导航
function navigateToPage(pageName) {
    // 隐藏所有页面
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });

    // 显示目标页面
    const page = document.getElementById(pageName + '-page');
    if (page) {
        page.classList.add('active');
    }

    // 更新导航链接状态
    document.querySelectorAll('.nav-link[data-page]').forEach(link => {
        link.classList.remove('active');
        if (link.dataset.page === pageName) {
            link.classList.add('active');
        }
    });

    // 页面特定的初始化
    if (pageName === 'addemployee') {
        loadEmployees();
    } else if (pageName === 'comparison') {
        // 对比页面不需要特殊初始化
    }
}

// 模型选择
function selectModel(modelName) {
    currentModel = modelName;
    document.getElementById('current-model-display').textContent = 
        modelName === 'model_1' ? '模型 1' : 
        modelName === 'model_2' ? '模型 2' : 
        '模型 3 (推荐)';
    
    showToast(`已切换到 ${modelName}`, 'info');
}

// 签到功能
async function handleCheckIn() {
    if (!recognitionResults.success || !recognitionResults.employee_id) {
        showToast('请先进行人脸识别', 'error');
        return;
    }

    try {
        const employee = await API.getEmployee(recognitionResults.employee_id);
        
        const record = {
            employee_id: employee.id,
            date: new Date().toISOString().split('T')[0],
            check_in_time: new Date().toISOString(),
            status: 'present',
            recognition_confidence: recognitionResults.confidence,
            model_used: currentModel
        };

        await API.createAttendanceRecord(record);
        showToast('签到成功', 'success');
        await loadAttendanceRecords();
    } catch (error) {
        console.error('签到失败:', error);
        showToast('签到失败: ' + error.message, 'error');
    }
}

// 签退功能
async function handleCheckOut() {
    if (!recognitionResults.success || !recognitionResults.employee_id) {
        showToast('请先进行人脸识别', 'error');
        return;
    }

    try {
        const employee = await API.getEmployee(recognitionResults.employee_id);
        
        const record = {
            employee_id: employee.id,
            date: new Date().toISOString().split('T')[0],
            check_out_time: new Date().toISOString(),
            status: 'present',
            recognition_confidence: recognitionResults.confidence,
            model_used: currentModel
        };

        await API.createAttendanceRecord(record);
        showToast('签退成功', 'success');
        await loadAttendanceRecords();
    } catch (error) {
        console.error('签退失败:', error);
        showToast('签退失败: ' + error.message, 'error');
    }
}

// 加载考勤记录
async function loadAttendanceRecords() {
    try {
        const date = document.getElementById('record-date').value;
        const data = await API.getAttendanceByDate(date);
        
        const tbody = document.getElementById('records-tbody');
        
        if (data.records && data.records.length > 0) {
            tbody.innerHTML = data.records.map(record => `
                <tr>
                    <td>${record.employee_id}</td>
                    <td>${record.employee_name || '未知'}</td>
                    <td>${new Date(record.check_in_time).toLocaleTimeString() || '--'}</td>
                    <td>${new Date(record.check_out_time).toLocaleTimeString() || '--'}</td>
                    <td>${record.status}</td>
                    <td>${(record.recognition_confidence * 100).toFixed(2)}%</td>
                </tr>
            `).join('');
        } else {
            tbody.innerHTML = '<tr class="empty-row"><td colspan="6">暂无记录</td></tr>';
        }
    } catch (error) {
        console.error('加载记录失败:', error);
        showToast('加载记录失败', 'error');
    }
}

// 加载员工列表
async function loadEmployees() {
    try {
        allEmployees = await API.getEmployees();
        displayEmployeeList();
    } catch (error) {
        console.error('加载员工失败:', error);
        showToast('加载员工列表失败', 'error');
    }
}

// 显示员工列表
function displayEmployeeList() {
    const tbody = document.getElementById('employee-tbody');
    
    if (allEmployees && allEmployees.length > 0) {
        tbody.innerHTML = allEmployees.map(emp => `
            <tr>
                <td>${emp.employee_id}</td>
                <td>${emp.name}</td>
                <td>${emp.department || '未分类'}</td>
                <td>
                    <button class="btn btn-secondary" onclick="deleteEmployeeRow('${emp.employee_id}')">
                        删除
                    </button>
                </td>
            </tr>
        `).join('');
    } else {
        tbody.innerHTML = '<tr class="empty-row"><td colspan="4">暂无员工</td></tr>';
    }
}

// 提交新员工
async function submitEmployee() {
    try {
        const employeeId = document.getElementById('employee-id').value;
        const employeeName = document.getElementById('employee-name').value;
        const department = document.getElementById('employee-department').value;
        const photoInput = document.getElementById('employee-photo');

        if (!employeeId || !employeeName || !department || !photoInput.files.length) {
            showToast('请填写所有必填项和上传照片', 'error');
            return;
        }

        showLoadingIndicator(true);

        const imageFile = photoInput.files[0];
        const result = await API.registerEmployeeWithImage(
            { employee_id: employeeId, name: employeeName, department },
            imageFile
        );

        showToast('员工添加成功', 'success');
        clearEmployeeForm();
        await loadEmployees();
    } catch (error) {
        console.error('添加员工失败:', error);
        showToast('添加员工失败: ' + error.message, 'error');
    } finally {
        showLoadingIndicator(false);
    }
}

// 清空员工表单
function clearEmployeeForm() {
    document.getElementById('employee-id').value = '';
    document.getElementById('employee-name').value = '';
    document.getElementById('employee-department').value = '';
    document.getElementById('employee-photo').value = '';
    document.getElementById('photo-preview').innerHTML = '<span class="preview-placeholder">📷 选择照片</span>';
}

// 删除员工
async function deleteEmployeeRow(employeeId) {
    if (confirm('确定要删除这名员工吗？')) {
        try {
            await API.deleteEmployee(employeeId);
            showToast('员工已删除', 'success');
            await loadEmployees();
        } catch (error) {
            console.error('删除员工失败:', error);
            showToast('删除失败', 'error');
        }
    }
}

// 加载对比数据
async function loadComparisonData() {
    try {
        showLoadingIndicator(true);

        // 获取模型列表（模拟数据，实际应该从后端获取）
        const models = await API.getAvailableModels();
        
        // 生成模拟的性能数据
        const performanceData = generatePerformanceData();
        
        updatePerformanceDisplay(performanceData);
        drawComparisonChart(performanceData);
        
        showToast('对比数据已加载', 'success');
    } catch (error) {
        console.error('加载对比数据失败:', error);
        showToast('加载失败', 'error');
    } finally {
        showLoadingIndicator(false);
    }
}

// 生成性能数据（模拟）
function generatePerformanceData() {
    return {
        model_1: {
            accuracy: 0.93,
            precision: 0.94,
            recall: 0.92,
            time: 450
        },
        model_2: {
            accuracy: 0.95,
            precision: 0.96,
            recall: 0.94,
            time: 380
        },
        model_3: {
            accuracy: 0.97,
            precision: 0.98,
            recall: 0.96,
            time: 320
        }
    };
}

// 更新性能显示
function updatePerformanceDisplay(data) {
    Object.keys(data).forEach(model => {
        const metrics = data[model];
        document.getElementById(`${model}-accuracy`).textContent = (metrics.accuracy * 100).toFixed(2) + '%';
        document.getElementById(`${model}-precision`).textContent = (metrics.precision * 100).toFixed(2) + '%';
        document.getElementById(`${model}-recall`).textContent = (metrics.recall * 100).toFixed(2) + '%';
        document.getElementById(`${model}-time`).textContent = metrics.time + ' ms';
    });
}

// 绘制对比图表
function drawComparisonChart(data) {
    const canvas = document.getElementById('comparison-chart');
    const ctx = canvas.getContext('2d');
    
    // 清空画布
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // 简单的柱状图
    const models = ['model_1', 'model_2', 'model_3'];
    const colors = ['#3b82f6', '#60a5fa', '#1e3a8a'];
    const barWidth = canvas.width / (models.length * 2);
    const maxValue = 100;
    
    models.forEach((model, index) => {
        const accuracy = data[model].accuracy * 100;
        const x = index * barWidth * 2 + barWidth / 2;
        const height = (accuracy / maxValue) * (canvas.height - 40);
        
        ctx.fillStyle = colors[index];
        ctx.fillRect(x, canvas.height - height - 20, barWidth, height);
        
        ctx.fillStyle = '#1f2937';
        ctx.font = '12px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(model, x + barWidth / 2, canvas.height - 5);
        ctx.fillText(accuracy.toFixed(1) + '%', x + barWidth / 2, canvas.height - height - 25);
    });
}

// 工具函数

// 显示/隐藏加载指示
function showLoadingIndicator(show) {
    const indicator = document.getElementById('loading-indicator');
    indicator.style.display = show ? 'flex' : 'none';
}

// 显示提示消息
function showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <span>${type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️'}</span>
        <span>${message}</span>
    `;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// 导出函数
window.deleteEmployeeRow = deleteEmployeeRow;
window.showToast = showToast;
window.showLoadingIndicator = showLoadingIndicator;
window.updateRecognitionResult = (result, status) => {
    recognitionResults = result;
    const statusBox = document.getElementById('recognition-status');
    const detailsBox = document.getElementById('recognition-details');

    statusBox.className = 'status-box ' + (status === 'success' ? 'success' : 'error');
    statusBox.textContent = status === 'success' 
        ? `识别结果: 成功 - ${result.employee_id}` 
        : '识别结果: 失败';

    detailsBox.innerHTML = `
        <p>置信度: ${(result.confidence * 100).toFixed(2)}%</p>
        <p>使用模型: ${result.model_used || currentModel}</p>
        <p>${result.message || ''}</p>
    `;
};
