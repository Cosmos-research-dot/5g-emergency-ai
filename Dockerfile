FROM node:18-alpine

WORKDIR /app

# Install system dependencies for Python modules
RUN apk add --no-cache python3 make g++ gcc

# Copy package files
COPY package*.json ./

# Install Node dependencies
RUN npm ci --only=production

# Copy ML models and scripts
COPY ml_models/ ./ml_models/
COPY requirements.txt ./

# Install Python dependencies
RUN pip install -r requirements.txt

# Copy application files
COPY api/ ./api/
COPY tests/ ./tests/
COPY docs/ ./docs/

# Create necessary directories
RUN mkdir -p logs data/processed models

# Expose ports
EXPOSE 3000 9090

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD node -e "require('http').get('http://localhost:3000/health', (r) => {if (r.statusCode !== 200) throw new Error(r.statusCode)})"

# Start application
CMD ["npm", "start"]
