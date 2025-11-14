/**
 * Main application entry point
 */

import { api } from './api.js';

// DOM elements
const usersList = document.getElementById('users-list');
const createUserForm = document.getElementById('create-user-form');
const loadingEl = document.getElementById('loading');
const errorEl = document.getElementById('error');

/**
 * Display error message
 */
function showError(message) {
  errorEl.textContent = message;
  errorEl.style.display = 'block';
}

/**
 * Hide error message
 */
function hideError() {
  errorEl.style.display = 'none';
}

/**
 * Show/hide loading indicator
 */
function setLoading(isLoading) {
  loadingEl.style.display = isLoading ? 'block' : 'none';
}

/**
 * Render users list
 */
function renderUsers(users) {
  if (users.length === 0) {
    usersList.innerHTML = '<li class="empty">No users yet</li>';
    return;
  }

  usersList.innerHTML = users
    .map(
      (user) => `
      <li class="user-item">
        <div class="user-info">
          <strong>${escapeHtml(user.name)}</strong>
          <span class="user-email">${escapeHtml(user.email)}</span>
        </div>
        <button class="delete-btn" data-user-id="${user.id}">Delete</button>
      </li>
    `
    )
    .join('');

  // Add delete button listeners
  document.querySelectorAll('.delete-btn').forEach((btn) => {
    btn.addEventListener('click', async (e) => {
      const userId = parseInt(e.target.dataset.userId);
      if (confirm('Are you sure you want to delete this user?')) {
        await deleteUser(userId);
      }
    });
  });
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

/**
 * Load and display users
 */
async function loadUsers() {
  try {
    hideError();
    setLoading(true);
    const users = await api.users.list();
    renderUsers(users);
  } catch (error) {
    console.error('Failed to load users:', error);
    showError(`Failed to load users: ${error.message}`);
  } finally {
    setLoading(false);
  }
}

/**
 * Create a new user
 */
async function createUser(userData) {
  try {
    hideError();
    await api.users.create(userData);
    createUserForm.reset();
    await loadUsers();
  } catch (error) {
    console.error('Failed to create user:', error);
    showError(`Failed to create user: ${error.message}`);
  }
}

/**
 * Delete a user
 */
async function deleteUser(userId) {
  try {
    hideError();
    await api.users.delete(userId);
    await loadUsers();
  } catch (error) {
    console.error('Failed to delete user:', error);
    showError(`Failed to delete user: ${error.message}`);
  }
}

/**
 * Initialize application
 */
async function init() {
  // Check backend health
  try {
    const health = await api.health();
    console.log('Backend health:', health);
  } catch (error) {
    console.error('Backend health check failed:', error);
    showError('Cannot connect to backend server');
  }

  // Load initial users
  await loadUsers();

  // Set up form submission
  createUserForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    const userData = {
      name: formData.get('name'),
      email: formData.get('email'),
    };
    await createUser(userData);
  });
}

// Start the application
init();
