# Omnisend Connector — UI Component Plan

## Sidebar (`omnisend_sidebar`, slot='left')
- Header: Text 'Omnisend' (variant='heading')
- Subtitle: Caption description of marketing integration
- Divider
- Connection Form:
  - Input: Label 'Connection Label', placeholder='e.g. Acme Omnisend'
  - Input: Label 'Omnisend API Key', type='password', placeholder='Enter Omnisend v3 API Key'
  - Action Button: 'Connect Omnisend' (variant='primary')
- Help Modal: Step-by-step setup walkthrough
- Connected Accounts List: Active connections with status badge and disconnect action
