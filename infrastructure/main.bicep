targetScope = 'resourceGroup'

@description('Existing Azure Storage Account name')
param storageAccountName string

@description('Existing Azure Function App name')
param functionAppName string

@description('Existing Flex Consumption hosting plan name')
param hostingPlanName string

@description('Existing Azure Static Web App name')
param staticWebAppName string

// Reference existing resources only. No resources will be created or modified.

resource storageAccount 'Microsoft.Storage/storageAccounts@2023-05-01' existing = {
  name: storageAccountName
}

resource hostingPlan 'Microsoft.Web/serverfarms@2023-12-01' existing = {
  name: hostingPlanName
}

resource functionApp 'Microsoft.Web/sites@2023-12-01' existing = {
  name: functionAppName
}

resource staticWebApp 'Microsoft.Web/staticSites@2023-12-01' existing = {
  name: staticWebAppName
}

output storageAccountName string = storageAccount.name
output storageAccountId string = storageAccount.id

output hostingPlanName string = hostingPlan.name
output hostingPlanSku string = hostingPlan.sku.name

output functionAppName string = functionApp.name
output functionAppId string = functionApp.id

output staticWebAppName string = staticWebApp.name
output staticWebAppId string = staticWebApp.id
output staticWebAppUrl string = 'https://${staticWebApp.properties.defaultHostname}'
// Additional Azure resource inventory outputs
output storageAccountLocation string = storageAccount.location
output storageBlobEndpoint string = storageAccount.properties.primaryEndpoints.blob

output hostingPlanLocation string = hostingPlan.location

output functionAppLocation string = functionApp.location
output functionAppHostName string = functionApp.properties.defaultHostName
output functionAppState string = functionApp.properties.state

output staticWebAppLocation string = staticWebApp.location
output staticWebAppDefaultHostname string = staticWebApp.properties.defaultHostname
