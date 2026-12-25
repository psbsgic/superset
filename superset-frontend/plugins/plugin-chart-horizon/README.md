
## @superset-ui/plugin-chart-horizon

[![Version](https://img.shields.io/npm/v/@superset-ui/plugin-chart-horizon.svg?style=flat)](https://www.npmjs.com/package/@superset-ui/plugin-chart-horizon)
[![Libraries.io](https://img.shields.io/librariesio/release/npm/%40superset-ui%2Fplugin-chart-horizon?style=flat)](https://libraries.io/npm/@superset-ui%2Fplugin-chart-horizon)

This plugin provides Horizon for Superset.

### Usage

Configure `key`, which can be any `string`, and register the plugin. This `key` will be used to
lookup this chart throughout the app.

```js
import HorizonChartPlugin from '@superset-ui/plugin-chart-horizon';

new HorizonChartPlugin().configure({ key: 'horizon' }).register();
```

Then use it via `SuperChart`. See
[storybook](https://apache-superset.github.io/superset-ui-plugins/?selectedKind=plugin-chart-horizon)
for more details.

```js
<SuperChart
  chartType="horizon"
  width={600}
  height={600}
  formData={...}
  queriesData={[{
    data: {...},
  }]}
/>
```
