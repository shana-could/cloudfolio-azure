FROM nginx:alpine

LABEL project="CloudFolio"
LABEL description="CloudFolio Portfolio Website"

WORKDIR /usr/share/nginx/html

COPY index.html .
COPY style.css .
COPY script.js .

COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
