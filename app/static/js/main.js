document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const browseBtn = document.getElementById('browse-btn');
    const progressContainer = document.getElementById('progress-container');
    const progressFill = document.getElementById('progress-fill');
    const resultContainer = document.getElementById('result-container');
    const shareLink = document.getElementById('share-link');
    const copyBtn = document.getElementById('copy-btn');
    const expiryTime = document.getElementById('expiry-time');

    if (browseBtn) {
        browseBtn.addEventListener('click', () => fileInput.click());
    }

    if (fileInput) {
        fileInput.addEventListener('change', handleFileSelect);
    }

    if (dropZone) {
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });

        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });

        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            if (e.dataTransfer.files.length) {
                uploadFile(e.dataTransfer.files[0]);
            }
        });
    }

    if (copyBtn) {
        copyBtn.addEventListener('click', () => {
            shareLink.select();
            document.execCommand('copy');
            copyBtn.textContent = 'Copied!';
            setTimeout(() => copyBtn.textContent = 'Copy', 2000);
        });
    }

    function handleFileSelect(e) {
        if (e.target.files.length) {
            uploadFile(e.target.files[0]);
        }
    }

    function uploadFile(file) {
        dropZone.classList.add('hidden');
        progressContainer.classList.remove('hidden');

        const formData = new FormData();
        formData.append('file', file);

        const xhr = new XMLHttpRequest();
        xhr.open('POST', '/upload', true);

        xhr.upload.onprogress = (e) => {
            if (e.lengthComputable) {
                const percentComplete = (e.loaded / e.total) * 100;
                progressFill.style.width = percentComplete + '%';
            }
        };

        xhr.onload = () => {
            if (xhr.status === 200) {
                const response = JSON.parse(xhr.responseText);
                progressContainer.classList.add('hidden');
                resultContainer.classList.remove('hidden');
                shareLink.value = response.link;
                expiryTime.textContent = new Date(response.expiry).toLocaleString();
            } else {
                alert('Upload failed: ' + xhr.responseText);
                progressContainer.classList.add('hidden');
                dropZone.classList.remove('hidden');
            }
        };

        xhr.onerror = () => {
            alert('Upload failed due to network error.');
            progressContainer.classList.add('hidden');
            dropZone.classList.remove('hidden');
        };

        xhr.send(formData);
    }
});
