FROM node:22-alpine

# Add a non-root user
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nextjs -u 1001

WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
COPY pnpm-lock.yaml* ./

# Install pnpm if not present and install dependencies
RUN npm install -g pnpm && \
    pnpm install && \
    chmod -R 755 node_modules/.bin/

# Copy the rest of the application (excluding node_modules)
COPY --chown=nextjs:nodejs . .

# Change ownership of the app directory
RUN chown -R nextjs:nodejs /app

# Switch to non-root user
USER nextjs

# Expose port
EXPOSE 5176

CMD ["pnpm", "run", "dev"]
