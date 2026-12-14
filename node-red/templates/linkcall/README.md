# Node-RED 5.0.10 and Function node link calls

[Node-RED 5.0](https://github.com/node-red/node-red/releases/tag/5.0.0) redesigned the editor and added reusable calls from Function nodes. [5.0.10](https://github.com/node-red/node-red/releases/tag/5.0.10) tightens validation of context paths, project files and runtime messages. The [runtime package](https://github.com/node-red/node-red/blob/5.0.10/package.json) requires Node.js 22.9 or later. Check `node -v` before upgrading a standalone runtime. For managed installations, check the bundled runtime.

## What this does

[Temperature conversion](node-red-flows/temperature.json) sends 68 degrees Fahrenheit through a reusable branch and displays 20 degrees Celsius. It uses only core nodes and has no Home Assistant connection.

```js
return await node.linkcall("F to C", msg, {timeout: 2000});
```

The [Function implementation](https://github.com/node-red/node-red/blob/5.0.10/packages/node_modules/@node-red/nodes/core/function/10-function.js) resolves the Link In name, clones the message by default and waits for a reply. The timeout is in milliseconds.

## Installation

Import the JSON into an empty workspace on Node-RED 5, deploy, click the 68 degree Inject node and look for the number 20 in Debug. The bottom branch converts the value and returns the message through Link Out.

## Troubleshooting

Keep the Link In name unique. If you rename it, change the string in Convert too. If the call times out, check that Link Out is in return mode. A Catch node scoped to Convert can handle rejected calls. On 4.x use a separate Link Call node.

## Recovery

Delete the imported Temperature conversion tab and deploy. No packages or credentials need removal.
