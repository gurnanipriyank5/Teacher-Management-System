document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Auto-dismiss flash messages after 4 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300); // Wait for fade out
        }, 4000);
    });

    // 2. Validate Add Teacher Form to ensure no empty whitespace strings
    const addForm = document.getElementById('addTeacherForm');
    if(addForm) {
        addForm.addEventListener('submit', function(e) {
            const name = document.getElementById('name').value.trim();
            const subject = document.getElementById('subject').value.trim();
            const email = document.getElementById('email').value.trim();
            
            if(!name || !subject || !email) {
                e.preventDefault();
                alert("Please fill out all fields with valid information.");
            }
        });
    }

    // 3. Modal logic handling clicks outside the modal content window
    const modal = document.getElementById('editModal');
    window.addEventListener('click', function(e) {
        if (e.target === modal) {
            closeEditModal();
        }
    });

});

// Global functions for Edit Modal
function openEditModal(id, name, subject, email) {
    // Populate form fields
    document.getElementById('edit_name').value = name;
    document.getElementById('edit_subject').value = subject;
    document.getElementById('edit_email').value = email;
    
    // Set the form action URL
    const editForm = document.getElementById('editForm');
    editForm.action = `/update/${id}`;
    
    // Show Modal
    const modal = document.getElementById('editModal');
    modal.classList.add('show');
}

function closeEditModal() {
    const modal = document.getElementById('editModal');
    modal.classList.remove('show');
    
    // Reset form briefly
    setTimeout(() => {
        document.getElementById('editForm').reset();
    }, 200);
}
