
## @superset-ui/plugin-chart-partition

[![Version](https://img.shields.io/npm/v/@superset-ui/plugin-chart-partition.svg?style=flat)](https://www.npmjs.com/package/@superset-ui/plugin-chart-partition)
[![Libraries.io](https://img.shields.io/librariesio/release/npm/%40superset-ui%2Fplugin-chart-partition?style=flat)](https://libraries.io/npm/@superset-ui%2Fplugin-chart-partition)

This plugin provides Partition for Superset.

### Usage

Configure `key`, which can be any `string`, and register the plugin. This `key` will be used to
lookup this chart throughout the app.

```js
import PartitionChartPlugin from '@superset-ui/plugin-chart-partition';

new PartitionChartPlugin().configure({ key: 'partition' }).register();
```

Then use it via `SuperChart`. See
[storybook](https://apache-superset.github.io/superset-ui-plugins/?selectedKind=plugin-chart-partition)
for more details.

```js
<SuperChart
  chartType="partition"
  width={600}
  height={600}
  formData={...}
  queriesData={[{
    data: {...},
  }]}
/>
```
