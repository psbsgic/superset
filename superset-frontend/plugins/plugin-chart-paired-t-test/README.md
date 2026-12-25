
## @superset-ui/plugin-chart-paired-t-test

[![Version](https://img.shields.io/npm/v/@superset-ui/plugin-chart-paired-t-test.svg?style=flat)](hhttps://www.npmjs.com/package/@superset-ui/plugin-chart-paired-t-test)
[![Libraries.io](https://img.shields.io/librariesio/release/npm/%40superset-ui%2Fplugin-chart-paired-t-test?style=flat)](https://libraries.io/npm/@superset-ui%2Fplugin-chart-paired-t-test)

This plugin provides Paired T Test for Superset.

### Usage

Configure `key`, which can be any `string`, and register the plugin. This `key` will be used to
lookup this chart throughout the app.

```js
import PairedTTestChartPlugin from '@superset-ui/plugin-chart-paired-t-test';

new PairedTTestChartPlugin().configure({ key: 'paired-t-test' }).register();
```

Then use it via `SuperChart`. See
[storybook](https://apache-superset.github.io/superset-ui-plugins/?selectedKind=plugin-chart-paired-t-test)
for more details.

```js
<SuperChart
  chartType="paired-t-test"
  width={600}
  height={600}
  formData={...}
  queriesData={[{
    data: {...},
  }]}
/>
```
