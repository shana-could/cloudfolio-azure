FROM mcr.microsoft.com/azure-functions/python:4-python3.12

ENV AzureWebJobsScriptRoot=/home/site/wwwroot
ENV AzureFunctionsJobHost__Logging__Console__IsEnabled=true

WORKDIR /home/site/wwwroot

COPY requirements.txt .

RUN pip install --no-cache-dir \
    --target="/home/site/wwwroot/.python_packages/lib/site-packages" \
    -r requirements.txt

COPY . .
