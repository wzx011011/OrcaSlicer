# Six measured runs per variant and input

wall_ms is the full CLI. span covers support generation. C is summed contour time across threads.

|Case|Mode|Variant|Median ms|Min ms|Max ms|
|---|---|---|---:|---:|---:|
|array|wall_ms|baseline|453.466|450.317|462.471|
|array|wall_ms|pr_neon|440.394|434.615|446.103|
|array|wall_ms|pr_fallback|442.934|439.255|446.912|
|array|span|baseline|24.989|23.503|29.007|
|array|span|pr_neon|14.326|12.911|16.297|
|array|span|pr_fallback|15.479|13.688|17.371|
|array|C|baseline|103.239|101.995|105.375|
|array|C|pr_neon|43.475|42.151|44.732|
|array|C|pr_fallback|43.786|43.372|45.451|
|canopy|wall_ms|baseline|314.696|313.323|318.829|
|canopy|wall_ms|pr_neon|264.361|258.359|270.088|
|canopy|wall_ms|pr_fallback|263.684|261.454|271.298|
|canopy|span|baseline|84.911|84.574|85.395|
|canopy|span|pr_neon|30.948|30.710|31.289|
|canopy|span|pr_fallback|35.118|34.814|35.521|
|canopy|C|baseline|58.723|58.415|60.305|
|canopy|C|pr_neon|21.284|21.079|21.473|
|canopy|C|pr_fallback|21.365|21.295|21.425|
|rack|wall_ms|baseline|620.069|614.746|632.824|
|rack|wall_ms|pr_neon|549.314|542.265|585.887|
|rack|wall_ms|pr_fallback|552.388|545.153|596.466|
|rack|span|baseline|122.226|121.898|122.770|
|rack|span|pr_neon|50.713|49.307|50.974|
|rack|span|pr_fallback|55.215|54.553|55.315|
|rack|C|baseline|115.886|115.099|117.333|
|rack|C|pr_neon|37.676|37.126|38.062|
|rack|C|pr_fallback|38.175|37.918|38.801|
|panda|wall_ms|baseline|1441.284|1435.847|1444.538|
|panda|wall_ms|pr_neon|1386.783|1379.147|1397.575|
|panda|wall_ms|pr_fallback|1384.356|1379.510|1401.490|
|panda|span|baseline|371.406|367.011|373.901|
|panda|span|pr_neon|318.156|317.585|321.546|
|panda|span|pr_fallback|323.285|320.744|325.930|
|panda|C|baseline|88.845|88.516|91.698|
|panda|C|pr_neon|31.737|31.501|32.067|
|panda|C|pr_fallback|31.734|31.241|32.153|
