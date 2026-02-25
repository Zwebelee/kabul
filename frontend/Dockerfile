# frontend/Dockerfile
FROM node:25-alpine

WORKDIR /app

# Install dependencies first to leverage Docker cache
COPY package*.json ./

# Install the dependencies
RUN npm install

# Copy the rest of the application code to the working directory
COPY . .

# Build the React application
RUN npm run build

# Use a lightweight web server to serve the built application
FROM nginx:alpine

# Copy the built application from the previous stage to the Nginx web server's root directory
COPY --from=0 /app/dist /usr/share/nginx/html

# Expose port to the outside world
#TODO: make dynamic config from env
EXPOSE 5173

# Start the Nginx web server
CMD ["nginx", "-g", "daemon off;"]
