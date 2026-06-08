// API 配置
const API_BASE_URL = 'http://localhost:8000/api/v1';

// 工具函数
async function apiCall(endpoint, options = {}) {
    try {
        const url = `${API_BASE_URL}${endpoint}`;
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            throw new Error(`API 错误: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error(`API 调用失败: ${endpoint}`, error);
        throw error;
    }
}

// 员工相关 API
async function createEmployee(employeeData) {
    return apiCall('/employees', {
        method: 'POST',
        body: JSON.stringify(employeeData)
    });
}

async function getEmployees() {
    return apiCall('/employees');
}

async function getEmployee(employeeId) {
    return apiCall(`/employees/${employeeId}`);
}

async function updateEmployee(employeeId, data) {
    return apiCall(`/employees/${employeeId}`, {
        method: 'PUT',
        body: JSON.stringify(data)
    });
}

async function deleteEmployee(employeeId) {
    return apiCall(`/employees/${employeeId}`, {
        method: 'DELETE'
    });
}

// 人脸识别 API
async function recognizeFace(imageFile, employeeId = null) {
    const formData = new FormData();
    formData.append('file', imageFile);
    if (employeeId) {
        formData.append('employee_id', employeeId);
    }

    try {
        const url = `${API_BASE_URL}/recognition/recognize`;
        const response = await fetch(url, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`识别失败: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('人脸识别失败', error);
        throw error;
    }
}

async function registerFace(employeeId, imageFile) {
    const formData = new FormData();
    formData.append('employee_id', employeeId);
    formData.append('file', imageFile);

    try {
        const url = `${API_BASE_URL}/recognition/register-face`;
        const response = await fetch(url, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`注册失败: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('人脸注册失败', error);
        throw error;
    }
}

async function getAvailableModels() {
    return apiCall('/recognition/models');
}

// 考勤相关 API
async function createAttendanceRecord(recordData) {
    return apiCall('/attendance', {
        method: 'POST',
        body: JSON.stringify(recordData)
    });
}

async function getEmployeeAttendance(employeeId) {
    return apiCall(`/attendance/employee/${employeeId}`);
}

async function getAttendanceByDate(date) {
    return apiCall(`/attendance/date/${date}`);
}

// 上传相关 API
async function uploadEmployeeImage(employeeId, imageFile) {
    const formData = new FormData();
    formData.append('employee_id', employeeId);
    formData.append('file', imageFile);

    try {
        const url = `${API_BASE_URL}/upload/employee-image`;
        const response = await fetch(url, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`上传失败: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('上传失败', error);
        throw error;
    }
}

async function registerEmployeeWithImage(employeeData, imageFile) {
    const formData = new FormData();
    formData.append('employee_id', employeeData.employee_id);
    formData.append('name', employeeData.name);
    formData.append('department', employeeData.department || '');
    formData.append('file', imageFile);

    try {
        const url = `${API_BASE_URL}/upload/register-employee`;
        const response = await fetch(url, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`注册失败: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('员工注册失败', error);
        throw error;
    }
}

// 健康检查
async function healthCheck() {
    try {
        return await apiCall('/health');
    } catch (error) {
        console.error('系统健康检查失败', error);
        return { status: 'unhealthy' };
    }
}

// 导出函数
window.API = {
    createEmployee,
    getEmployees,
    getEmployee,
    updateEmployee,
    deleteEmployee,
    recognizeFace,
    registerFace,
    getAvailableModels,
    createAttendanceRecord,
    getEmployeeAttendance,
    getAttendanceByDate,
    uploadEmployeeImage,
    registerEmployeeWithImage,
    healthCheck
};
