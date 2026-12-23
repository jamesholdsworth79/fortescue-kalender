## FontBakery report

fontbakery version: 1.1.0







## Check results



<details><summary>[13] FortescueKalender-Regular.ttf</summary>
<div>
<details>
    <summary>💥 <b>ERROR</b> Check METADATA.pb includes production subsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-includes-production-subsets">googlefonts/metadata/includes_production_subsets</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 125, in _get
    return getattr(self.context, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the axes match between the font and the Google Fonts version. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-axes-match">googlefonts/axes_match</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 371, in remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check font follows the Google Fonts CJK vertical metric schema <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-cjk-vertical-metrics">googlefonts/cjk_vertical_metrics</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the vertical metrics of a CJK family are similar to the same family hosted on Google Fonts. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-cjk-vertical-metrics-regressions">googlefonts/cjk_vertical_metrics_regressions</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 381, in regular_remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check font follows the Google Fonts vertical metric schema <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vertical-metrics">googlefonts/vertical_metrics</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>💥 <b>ERROR</b> Check if the vertical metrics of a family are similar to the same family hosted on Google Fonts. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vertical-metrics-regressions">googlefonts/vertical_metrics_regressions</a></summary>
    <div>







* 💥 **ERROR** <p>Failed with ProxyError: HTTPSConnectionPool(host='fonts.google.com', port=443): Max retries exceeded with url: /metadata/fonts (Caused by ProxyError('Unable to connect to proxy', OSError('Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)')))</p>
<pre><code>  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 152, in _get_check_dependencies
    val = bool(self._get(name, identity.iterargs, condition=True))
               ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checkrunner.py&quot;, line 134, in _get
    return getattr(specific_thing, name)
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 381, in regular_remote_style
    remote_styles = font.remote_styles
                    ^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 333, in remote_styles
    if not font.context.network or not font.listed_on_gfonts_api:
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 254, in listed_on_gfonts_api
    for item in font.context.production_metadata[&quot;familyMetadataList&quot;]:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/usr/local/lib/python3.13/functools.py&quot;, line 1025, in __get__
    val = self.func(instance)
  File &quot;/usr/local/lib/python3.13/site-packages/fontbakery/checks/vendorspecific/googlefonts/conditions.py&quot;, line 487, in production_metadata
    return requests.get(meta_url, timeout=context.config.get(&quot;timeout&quot;)).json()
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 87, in get
    return request(&quot;get&quot;, url, params=params, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/api.py&quot;, line 71, in request
    return session.request(method=method, url=url, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 651, in request
    resp = self.send(prep, **send_kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/sessions.py&quot;, line 784, in send
    r = adapter.send(request, **kwargs)
  File &quot;/root/.local/lib/python3.13/site-packages/requests/adapters.py&quot;, line 723, in send
    raise ProxyError(e, request=request)

</code></pre>
 [code: error]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#contour-count">contour_count</a></summary>
    <div>







* ⚠️ **WARN** <p>This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are infered from the typical ammounts of contours observed in a large collection of reference font families. The divergences listed below may simply indicate a significantly different design on some of your glyphs. On the other hand, some of these may flag actual bugs in the font such as glyphs mapped to an incorrect codepoint. Please consider reviewing the design and codepoint assignment of these to make sure they are correct.</p>
<p>The following glyphs do not have the recommended number of contours:</p>
<pre><code>- Glyph name: dollar	Contours detected: 4	Expected: 1, 3 or 5

- Glyph name: at	Contours detected: 4	Expected: 2

- Glyph name: R	Contours detected: 3	Expected: 1 or 2

- Glyph name: germandbls	Contours detected: 2	Expected: 1

- Glyph name: aogonek	Contours detected: 3	Expected: 2

- Glyph name: eogonek	Contours detected: 3	Expected: 2

- Glyph name: Racute	Contours detected: 4	Expected: 3

- Glyph name: Rcaron	Contours detected: 4	Expected: 3

- Glyph name: Uogonek	Contours detected: 2	Expected: 1

- Glyph name: uogonek	Contours detected: 2	Expected: 1

- 11 more.
</code></pre>
<p>Use -F or --full-lists to disable shortening of long lists.</p>
 [code: contour-count]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Validate size, and resolution of article images, and ensure article page has minimum length and includes visual assets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-article-images">googlefonts/article/images</a></summary>
    <div>







* ⚠️ **WARN** <p>Family metadata at fonts/ttf does not have an article.</p>
 [code: lacks-article]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-unreachable-subsetting">googlefonts/metadata/unreachable_subsetting</a></summary>
    <div>







* ⚠️ **WARN** <p>The following codepoints supported by the font are not covered by
any subsets defined in the font's metadata file, and will never
be served. You can solve this by either manually adding additional
subset declarations to METADATA.pb, or by editing the glyphset
definitions.</p>
<ul>
<li>U+02D8 BREVE: try adding one of: canadian-aboriginal, yi</li>
<li>U+02D9 DOT ABOVE: try adding one of: canadian-aboriginal, yi</li>
<li>U+02DB OGONEK: try adding one of: canadian-aboriginal, yi</li>
<li>U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: math, coptic, tifinagh, cherokee</li>
<li>U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh</li>
<li>U+0307 COMBINING DOT ABOVE: try adding one of: math, canadian-aboriginal, syriac, coptic, hebrew, tai-le, todhri, malayalam, duployan, old-permic, tifinagh</li>
<li>U+030A COMBINING RING ABOVE: try adding one of: duployan, syriac</li>
<li>U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: osage, cherokee</li>
<li>U+030C COMBINING CARON: try adding one of: tai-le, cherokee</li>
<li>U+0326 COMBINING COMMA BELOW: try adding math
3 more.</li>
</ul>
<p>Use -F or --full-lists to disable shortening of long lists.</p>
<p>Or you can add the above codepoints to one of the subsets supported by the font: <code>latin</code>, <code>latin-ext</code></p>
 [code: unreachable-subsetting]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Shapes languages in all GF glyphsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-glyphsets-shape-languages">googlefonts/glyphsets/shape_languages</a></summary>
    <div>







* ⚠️ **WARN** <p>GF_TransLatin_Arabic glyphset:</p>
<table>
<thead>
<tr>
<th align="left">WARN messages</th>
<th align="left">Languages</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǿ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǿ</td>
<td align="left">da_Latn (Danish)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ſ</td>
<td align="left">de_Latn (German)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ʻ</td>
<td align="left">en_Latn (English)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ȟ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŋ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŝ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ţ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǯ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ȟ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŋ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŝ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ţ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǯ</td>
<td align="left">fi_Latn (Finnish)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǔ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ſ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǔ</td>
<td align="left">fr_Latn (French)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ẽ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ĩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ũ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ẽ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ĩ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ũ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Aogonek when shaping the text 'Ą́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Aogonek when shaping the text 'Ą̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Eogonek when shaping the text 'Ę́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Eogonek when shaping the text 'Ę̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Edotaccent when shaping the text 'Ė́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Edotaccent when shaping the text 'Ė̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Idotaccent when shaping the text 'İ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Idotaccent when shaping the text 'İ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to Idotaccent when shaping the text 'İ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to Idotaccent when shaping the text 'İ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Idotaccent when shaping the text 'İ̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Idotaccent when shaping the text 'İ̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Iogonek when shaping the text 'Į́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach dotaccentcomb to Iogonek when shaping the text 'Į̇́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Iogonek when shaping the text 'Į̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach dotaccentcomb to Iogonek when shaping the text 'Į̇̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Uogonek when shaping the text 'Ų́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Uogonek when shaping the text 'Ų̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to Umacron when shaping the text 'Ū́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to Umacron when shaping the text 'Ū̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to aogonek when shaping the text 'ą́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to aogonek when shaping the text 'ą̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to eogonek when shaping the text 'ę́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to eogonek when shaping the text 'ę̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to edotaccent when shaping the text 'ė́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to edotaccent when shaping the text 'ė̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to iogonek.dotless when shaping the text 'į́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach dotaccentcomb to iogonek.dotless when shaping the text 'į̇́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to iogonek.dotless when shaping the text 'į̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach dotaccentcomb to iogonek.dotless when shaping the text 'į̇̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to uogonek when shaping the text 'ų́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to uogonek when shaping the text 'ų̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to umacron when shaping the text 'ū́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to umacron when shaping the text 'ū̃'</td>
<td align="left">lt_Latn (Lithuanian)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŗ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŗ</td>
<td align="left">lv_Latn (Latvian)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǎ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŋ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ŧ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǎ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŋ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ŧ</td>
<td align="left">nb_Latn (Norwegian Bokmål)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ĳ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ĳ</td>
<td align="left">nl_Latn (Dutch)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ţ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ţ</td>
<td align="left">ro_Latn (Romanian)</td>
</tr>
</tbody>
</table>
 [code: warning-language-shaping]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Do any segments have colinear vectors? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-colinear-vectors">outline_colinear_vectors</a></summary>
    <div>







* ⚠️ **WARN** <p>The following glyphs have colinear vectors:</p>
<pre><code>* Abreve (U+0102): L&lt;&lt;323.0,836.0&gt;--&lt;337.0,836.0&gt;&gt; -&gt; L&lt;&lt;337.0,836.0&gt;--&lt;352.0,835.0&gt;&gt;

* Ebreve (U+0114): L&lt;&lt;258.0,836.0&gt;--&lt;272.0,836.0&gt;&gt; -&gt; L&lt;&lt;272.0,836.0&gt;--&lt;287.0,835.0&gt;&gt;

* Euro (U+20AC): L&lt;&lt;24.0,315.0&gt;--&lt;55.0,314.0&gt;&gt; -&gt; L&lt;&lt;55.0,314.0&gt;--&lt;85.0,314.0&gt;&gt;

* Euro (U+20AC): L&lt;&lt;85.0,264.0&gt;--&lt;55.0,264.0&gt;&gt; -&gt; L&lt;&lt;55.0,264.0&gt;--&lt;24.0,265.0&gt;&gt;

* Gbreve (U+011E): L&lt;&lt;205.0,836.0&gt;--&lt;219.0,836.0&gt;&gt; -&gt; L&lt;&lt;219.0,836.0&gt;--&lt;234.0,835.0&gt;&gt;

* Germandbls (U+1E9E): L&lt;&lt;48.0,697.0&gt;--&lt;110.0,697.0&gt;&gt; -&gt; L&lt;&lt;110.0,697.0&gt;--&lt;171.0,696.0&gt;&gt;

* Ibreve (U+012C): L&lt;&lt;154.0,836.0&gt;--&lt;168.0,836.0&gt;&gt; -&gt; L&lt;&lt;168.0,836.0&gt;--&lt;183.0,835.0&gt;&gt;

* Obreve (U+014E): L&lt;&lt;236.0,836.0&gt;--&lt;250.0,836.0&gt;&gt; -&gt; L&lt;&lt;250.0,836.0&gt;--&lt;265.0,835.0&gt;&gt;

* Thorn (U+00DE): L&lt;&lt;182.0,486.0&gt;--&lt;181.0,469.0&gt;&gt; -&gt; L&lt;&lt;181.0,469.0&gt;--&lt;181.0,410.0&gt;&gt;

* Ubreve (U+016C): L&lt;&lt;223.0,836.0&gt;--&lt;237.0,836.0&gt;&gt; -&gt; L&lt;&lt;237.0,836.0&gt;--&lt;252.0,835.0&gt;&gt;

* 26 more.
</code></pre>
<p>Use -F or --full-lists to disable shortening of long lists.</p>
 [code: found-colinear-vectors]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Do outlines contain any semi-vertical or semi-horizontal lines? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#outline-semi-vertical">outline_semi_vertical</a></summary>
    <div>







* ⚠️ **WARN** <p>The following glyphs have semi-vertical/semi-horizontal lines:</p>
<pre><code>* paragraph (U+00B6): L&lt;&lt;234.0,648.0&gt;--&lt;233.0,465.0&gt;&gt;

* t (U+0074): L&lt;&lt;35.0,423.0&gt;--&lt;36.0,539.0&gt;&gt;

* tcaron (U+0165): L&lt;&lt;35.0,423.0&gt;--&lt;36.0,539.0&gt;&gt;

* underscore (U+005F): L&lt;&lt;502.0,-168.0&gt;--&lt;284.0,-167.0&gt;&gt;

* uni021B (U+021B): L&lt;&lt;35.0,423.0&gt;--&lt;36.0,539.0&gt;&gt;
</code></pre>
 [code: found-semi-vertical]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Checking OS/2 achVendID. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vendor-id">googlefonts/vendor_id</a></summary>
    <div>







* ⚠️ **WARN** <p>OS/2 VendorID value 'NONE' is not yet recognized. If you registered it recently, then it's safe to ignore this warning message. Otherwise, you should set it to your own unique 4 character code, and register it with Microsoft at <a href="https://www.microsoft.com/typography/links/vendorlist.aspx">https://www.microsoft.com/typography/links/vendorlist.aspx</a></p>
 [code: unknown]



</div>
</details>
</div>
</details>




### Summary

| 💥 ERROR | ☠ FATAL | 🔥 FAIL | ⚠️ WARN | ⏩ SKIP | ℹ️ INFO | ✅ PASS | 🔎 DEBUG | 
| ---|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 7 | 105 | 7 | 110 | 0 | 
| 3% | 0% | 0% | 3% | 45% | 3% | 47% | 0% | 



**Note:** The following loglevels were omitted in this report:


* SKIP
* INFO
* PASS
* DEBUG
