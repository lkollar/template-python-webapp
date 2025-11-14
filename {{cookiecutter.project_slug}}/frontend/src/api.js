/**
 * API client for communicating with the backend
 */

const API_BASE_URL = '/api';

class APIError extends Error {
  constructor(message, status, data) {
    super(message);
    this.name = 'APIError';
    this.status = status;
    this.data = data;
  }
}

/**
 * Make an API request
 * @param {string} endpoint - API endpoint (e.g., '/users')
 * @param {object} options - Fetch options
 * @returns {Promise<any>} Response data
 */
async function apiRequest(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;

  const config = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(url, config);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new APIError(
        errorData.detail || `HTTP error ${response.status}`,
        response.status,
        errorData
      );
    }

    // Handle 204 No Content
    if (response.status === 204) {
      return null;
    }

    return await response.json();
  } catch (error) {
    if (error instanceof APIError) {
      throw error;
    }
    throw new APIError('Network error or server unavailable', 0, { originalError: error });
  }
}

/**
 * API methods
 */
export const api = {
  /**
   * Health check
   */
  async health() {
    return apiRequest('/health');
  },

  /**
   * User endpoints
   */
  users: {
    /**
     * Get all users
     * @param {object} params - Query parameters
     * @returns {Promise<Array>} List of users
     */
    async list(params = {}) {
      const queryString = new URLSearchParams(params).toString();
      const endpoint = queryString ? `/users?${queryString}` : '/users';
      return apiRequest(endpoint);
    },

    /**
     * Get a single user
     * @param {number} userId - User ID
     * @returns {Promise<object>} User object
     */
    async get(userId) {
      return apiRequest(`/users/${userId}`);
    },

    /**
     * Create a new user
     * @param {object} userData - User data
     * @returns {Promise<object>} Created user
     */
    async create(userData) {
      return apiRequest('/users', {
        method: 'POST',
        body: JSON.stringify(userData),
      });
    },

    /**
     * Update a user
     * @param {number} userId - User ID
     * @param {object} userData - Updated user data
     * @returns {Promise<object>} Updated user
     */
    async update(userId, userData) {
      return apiRequest(`/users/${userId}`, {
        method: 'PATCH',
        body: JSON.stringify(userData),
      });
    },

    /**
     * Delete a user
     * @param {number} userId - User ID
     * @returns {Promise<null>}
     */
    async delete(userId) {
      return apiRequest(`/users/${userId}`, {
        method: 'DELETE',
      });
    },
  },
};

export { APIError };
