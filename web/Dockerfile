FROM nginxinc/nginx-unprivileged:stable-alpine

COPY site.conf /etc/nginx/conf.d/default.conf
COPY index.html style.css app.js /usr/share/nginx/html/