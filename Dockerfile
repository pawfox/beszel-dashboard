FROM node:22-alpine

WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm install --omit=dev && npm cache clean --force

COPY --chmod=644 server.js index.html manifest.webmanifest sw.js ./
COPY --chmod=755 icons ./icons/
RUN chmod -R a+rX /app/icons

ENV PORT=8091
EXPOSE 8091

USER node
CMD ["node", "server.js"]