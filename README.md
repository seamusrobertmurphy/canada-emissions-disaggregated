# Net emissions and removals from Canada's managed forestland with and without the disaggregation of natural disturbances



## Abstract

Escalating wildfire emissions worldwide are complicating national climate targets, carbon offset programs and greenhouse gas accounting. Under the IPCC Good Practice Guidance of 2003, national inventories counted all emissions and removals on managed land as human-caused, a convention later called the managed land proxy. However, reporting emissions from natural disturbances proves problematic for countries such as Canada, where one severe fire season can shift the land use sector from net sink to net source. The IPCC’s 2019 Refinement retained this proxy but allowed countries to disaggregate natural disturbances by a method of their own design. Canada’s inventory had done so since 2017, by stand disaggregation. From 1990 to 2024, the sector averaged a net source of 44.6 Mt CO2e a year with disaggregation and 119.9 without. In 2023, its largest fire year, Canada reported a net sink of 8.7 Mt CO2e with disaggregation and a net source of 991.3 without. Few studies have evaluated how disaggregation methods and baseline lengths interact on one national record. This study compared four disaggregation methods and three disturbance baselines on Canada’s annual net emissions, using the IPCC Tier 1 method and the National Burned Area Composite dataset. The inventory’s stand disaggregation was evaluated against no disaggregation, a standard deviation threshold rule and the 2013 Kyoto Protocol Supplement’s background level, on 13, 30 and 53 year baselines. Under the Tier 1 reconstruction, net emissions averaged 180.4 Mt CO2e a year with no disaggregation and 148.9 under the threshold rule, versus 44.6 under stand disaggregation. The threshold rule excluded only 2023 across all baselines. Under the background level, longer baselines excluded more years, from one (154.1 Mt CO2e a year) under the 13 year baseline to nine (108.3) under the 53 year baseline. Tier 1 emissions tracked the inventory’s in each fire year (r = 0.994, p < 0.001), though not in later years. These results support reporting net emissions alongside their disaggregation method and baseline length in national inventories and subnational carbon-credit programs.

![Fig. 1](03.outputs/PNG/fig-zones.png)

*Fig. 1 Global layers of the Tier 1 fire estimate beside national datasets of higher tiers, mapped at one scale in EPSG:3978. (a) FAO 2010 ecological zones used to stratify IPCC biomass consumption defaults (IPCC 2006 pp. 2.45–2.46); (b) Fire Behaviour Prediction System fuel types (2026 release) grouped by fuel category; (c) IPCC default soil classes; and (d) Canadian Forest Service peatland map showing bog and fen by canopy.*

*Tab. 1 Default parameters from the 2006 IPCC Guidelines (IPCC 2006 pp. 2.45–2.49) and 2013 Wetlands Supplement (Hiraishi et al. 2014 pp. 2.40–2.41) applied in the Tier 1 wildfire model for Canada’s managed forests. Biomass consumption is reported as mean (SE) for 2006 IPCC rows and mean [95% CI] for the organic soil row; combustion factor is reported as mean (SD). Wetlands Supplement emission factors are 362 g CO2-C kg-1, 95% CI [321, 403], and 9 g CH4 kg-1, 95% CI [5, 13]. Additional IPCC defaults for specific fire types (crown, surface, post-logging slash burn, land clearing, and all-fire averages), non-forest vegetation (shrublands, savanna grasslands, tundra, and 2006 peatland), and drained organic soils are provided in Tab. S1 in Supplementary Material.*

<table>
<thead>
<tr>
<th width="2000" align="left">Vegetation</th>
<th width="2000" align="left">Subcategory</th>
<th width="2000" align="left">Biomass consumption (t ha⁻¹)</th>
<th width="2000" align="left">Combustion factor</th>
<th width="2000" align="left">Emission factor row</th>
</tr>
</thead>
<tbody>
<tr><td align="left">Boreal forest</td><td align="left">Wildfire (general)</td><td align="left">52.8 (48.4)</td><td align="left">0.40 (0.06)</td><td align="left">Extra tropical forest</td></tr>
<tr><td align="left">Other temperate forests</td><td align="left">Wildfire</td><td align="left">19.8 (6.3)</td><td align="left"></td><td align="left">Extra tropical forest</td></tr>
<tr><td align="left">Organic soil, boreal and temperate</td><td align="left">Wildfire (undrained peat)</td><td align="left">66 [46, 86]</td><td align="left">1</td><td align="left">Wetlands Supplement, boreal and temperate</td></tr>
</tbody>
</table>

*Tab. 2 Four methods of disaggregating natural disturbance and Canada’s mean annual net emissions under each, 1990 to 2024 (Mt CO2e yr-1). SD, standard deviation; 13 yrs, 2012 to 2024; 30 yrs, 1995 to 2024; 53 yrs, 1972 to 2024.*

<table>
<thead>
<tr>
<th width="2000" align="left"></th>
<th width="2000" align="left">Mean net emissions (Mt CO2e a year)</th>
<th width="2000" align="left">Method</th>
<th width="2000" align="left">Disaggregation filter</th>
<th width="2000" align="left">Sampling method</th>
<th width="2000" align="left">Left out of the national total</th>
<th width="2000" align="left">Baseline extent</th>
<th width="2000" align="left">13 yrs</th>
<th width="2000" align="left">30 yrs</th>
<th width="2000" align="left">53 yrs</th>
</tr>
</thead>
<tbody>
<tr><td align="left">Stand disaggregation, Canada's inventory</td><td align="left">Stand with over 20% of biomass killed</td><td align="left">Every stand, every year</td><td align="left">That stand, until harvest age</td><td align="left">None</td><td align="left">44.6</td><td align="left">44.6</td><td align="left">44.6</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">No disaggregation</td><td align="left">None</td><td align="left">None</td><td align="left">Nothing</td><td align="left">None</td><td align="left">180.4</td><td align="left">180.4</td><td align="left">180.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">Threshold rule</td><td align="left">Year with burned area above mean plus 2 SD</td><td align="left">All baseline years</td><td align="left">All fire of that year</td><td align="left">13, 30 or 53 years to 2024</td><td align="left">148.9</td><td align="left">148.9</td><td align="left">148.9</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">Background level</td><td align="left">Year with burned area above mean plus 2 SD</td><td align="left">Baseline years left after years above mean plus 2 SD are removed, repeated until none is above</td><td align="left">Fire above the mean of those years</td><td align="left">13, 30 or 53 years to 2024</td><td align="left">154.1</td><td align="left">119.7</td><td align="left">108.3</td><td align="left"></td><td align="left"></td></tr>
</tbody>
</table>

![Fig. 2](03.outputs/PNG/fig-lines.png)

*Fig. 2 Natural disturbance in Canada’s inventory and in the Tier 1 estimate, 1972 to 2024. (a) Fuel burned; (b) trees killed and not burned; (c) post-fire emissions and removals; and (d) total natural disturbance, each combined with Canada’s insect and other disturbances. CBM-CFS3, Carbon Budget Model of the Canadian Forest Sector.*

*Tab. 3 Tier 1 fire estimate for Canada’s managed forest by ecological zone in 2023, with mean annual burned area for 1990 to 2024. Uncertainty denotes the Approach 1 half-width of the 95% confidence interval for CO2.*

<table>
<thead>
<tr>
<th width="2000" align="left">Ecological zone</th>
<th width="2000" align="left">Burned 1990 to 2024 (kha a year)</th>
<th width="2000" align="left">Burned 2023 (kha)</th>
<th width="2000" align="left">Biomass consumption (t/ha)</th>
<th width="2000" align="left">CO2 (Mt)</th>
<th width="2000" align="left">CH4 (kt)</th>
<th width="2000" align="left">N2O (kt)</th>
<th width="2000" align="left">CO2e (Mt)</th>
<th width="2000" align="left">Uncertainty (%)</th>
</tr>
</thead>
<tbody>
<tr><td align="left">Boreal tundra woodland</td><td align="left">427</td><td align="left">4591</td><td align="left">52.8</td><td align="left">380.3</td><td align="left">1139</td><td align="left">63.0</td><td align="left">428.9</td><td align="left">180</td></tr>
<tr><td align="left">Boreal coniferous forest</td><td align="left">594</td><td align="left">3600</td><td align="left">52.8</td><td align="left">298.2</td><td align="left">893</td><td align="left">49.4</td><td align="left">336.3</td><td align="left">180</td></tr>
<tr><td align="left">Temperate mountain system</td><td align="left">118</td><td align="left">638</td><td align="left">19.8</td><td align="left">19.8</td><td align="left">59</td><td align="left">3.3</td><td align="left">22.4</td><td align="left">64</td></tr>
<tr><td align="left">Boreal mountain system</td><td align="left">101</td><td align="left">215</td><td align="left">52.8</td><td align="left">17.8</td><td align="left">53</td><td align="left">3.0</td><td align="left">20.1</td><td align="left">180</td></tr>
<tr><td align="left">Temperate continental forest</td><td align="left">25</td><td align="left">91</td><td align="left">19.8</td><td align="left">2.8</td><td align="left">8</td><td align="left">0.5</td><td align="left">3.2</td><td align="left">64</td></tr>
<tr><td align="left">Temperate oceanic forest</td><td align="left">0</td><td align="left">2</td><td align="left">19.8</td><td align="left">0.1</td><td align="left">0</td><td align="left">0.0</td><td align="left">0.1</td><td align="left">64</td></tr>
<tr><td align="left">All zones</td><td align="left">1265</td><td align="left">9136</td><td align="left">50.2</td><td align="left">719.0</td><td align="left">2154</td><td align="left">119.2</td><td align="left">810.9</td><td align="left">175</td></tr>
</tbody>
</table>

*Tab. 4 Tier 1 fire estimate for 2023 by stratum for Canada and British Columbia (BC).*

<table>
<thead>
<tr>
<th width="2000" align="left">Stratum</th>
<th width="2000" align="left">Class</th>
<th width="2000" align="left">Canada burned (kha)</th>
<th width="2000" align="left">Canada vegetation CO2e (Mt)</th>
<th width="2000" align="left">Canada organic soil CO2e (Mt)</th>
<th width="2000" align="left">BC burned (kha)</th>
<th width="2000" align="left">BC vegetation CO2e (Mt)</th>
<th width="2000" align="left">BC organic soil CO2e (Mt)</th>
</tr>
</thead>
<tbody>
<tr><td align="left">Ignition</td><td align="left">Natural</td><td align="left">8511</td><td align="left">754.6</td><td align="left">216.3</td><td align="left">2081</td><td align="left">159.1</td><td align="left">79.2</td></tr>
<tr><td align="left"></td><td align="left">Human</td><td align="left">398</td><td align="left">35.3</td><td align="left">6.2</td><td align="left">46</td><td align="left">3.7</td><td align="left">0.0</td></tr>
<tr><td align="left"></td><td align="left">Unknown</td><td align="left">228</td><td align="left">21.1</td><td align="left">5.7</td><td align="left">2</td><td align="left">0.1</td><td align="left">0.0</td></tr>
<tr><td align="left">Month</td><td align="left">April to May</td><td align="left">4393</td><td align="left">408.8</td><td align="left">162.6</td><td align="left">1165</td><td align="left">108.4</td><td align="left">61.4</td></tr>
<tr><td align="left"></td><td align="left">June</td><td align="left">2710</td><td align="left">237.3</td><td align="left">37.9</td><td align="left">375</td><td align="left">24.3</td><td align="left">10.2</td></tr>
<tr><td align="left"></td><td align="left">July</td><td align="left">1369</td><td align="left">104.8</td><td align="left">22.4</td><td align="left">486</td><td align="left">22.3</td><td align="left">3.5</td></tr>
<tr><td align="left"></td><td align="left">August to October</td><td align="left">654</td><td align="left">59.4</td><td align="left">4.9</td><td align="left">103</td><td align="left">7.9</td><td align="left">4.1</td></tr>
<tr><td align="left"></td><td align="left">Other months</td><td align="left">9</td><td align="left">0.7</td><td align="left">0.4</td><td align="left">1</td><td align="left">0.1</td><td align="left">0.0</td></tr>
<tr><td align="left">Soil class</td><td align="left">Mineral</td><td align="left">6828</td><td align="left">595.8</td><td align="left">0.0</td><td align="left">1359</td><td align="left">91.5</td><td align="left">0.0</td></tr>
<tr><td align="left"></td><td align="left">Organic</td><td align="left">2189</td><td align="left">204.5</td><td align="left">228.2</td><td align="left">760</td><td align="left">71.0</td><td align="left">79.2</td></tr>
<tr><td align="left"></td><td align="left">Other</td><td align="left">120</td><td align="left">10.6</td><td align="left">0.0</td><td align="left">11</td><td align="left">0.5</td><td align="left">0.0</td></tr>
<tr><td align="left">Land cover</td><td align="left">Woody savanna, IGBP 8</td><td align="left">5292</td><td align="left">470.6</td><td align="left">155.0</td><td align="left">1089</td><td align="left">81.6</td><td align="left">58.0</td></tr>
<tr><td align="left"></td><td align="left">Forest, IGBP 1 to 5</td><td align="left">2316</td><td align="left">200.1</td><td align="left">49.8</td><td align="left">965</td><td align="left">76.7</td><td align="left">18.6</td></tr>
<tr><td align="left"></td><td align="left">Savanna, IGBP 9</td><td align="left">1235</td><td align="left">115.3</td><td align="left">21.5</td><td align="left">25</td><td align="left">2.3</td><td align="left">2.5</td></tr>
<tr><td align="left"></td><td align="left">Shrubland, IGBP 6 to 7</td><td align="left">114</td><td align="left">10.7</td><td align="left">0.5</td><td align="left">0</td><td align="left">0.0</td><td align="left">0.0</td></tr>
<tr><td align="left"></td><td align="left">Grassland, IGBP 10</td><td align="left">91</td><td align="left">6.5</td><td align="left">0.5</td><td align="left">42</td><td align="left">2.0</td><td align="left">0.1</td></tr>
<tr><td align="left"></td><td align="left">Other</td><td align="left">58</td><td align="left">5.1</td><td align="left">0.5</td><td align="left">7</td><td align="left">0.3</td><td align="left">0.0</td></tr>
<tr><td align="left"></td><td align="left">Wetland, IGBP 11</td><td align="left">29</td><td align="left">2.7</td><td align="left">0.3</td><td align="left">1</td><td align="left">0.0</td><td align="left">0.0</td></tr>
<tr><td align="left">All fires</td><td align="left"></td><td align="left">9136</td><td align="left">810.9</td><td align="left">228.2</td><td align="left">2130</td><td align="left">163.0</td><td align="left">79.2</td></tr>
</tbody>
</table>

![Fig. 3](03.outputs/PNG/fig-accounts.png)

*Fig. 3 Net emissions of the land-use sector by inventory category for Canada and British Columbia, 1990 to 2024. Lines show the sector total under stand disaggregation (as reported) and under no disaggregation.*

*Tab. 5 Canada’s annual net emissions under four methods of disaggregating natural disturbance using the Tier 1 natural disturbance series (alongside Canada’s reported total under stand disaggregation), 1990 to 2024 (Mt CO2e). 13 yrs, baseline of 2012 to 2024; 30 yrs, 1995 to 2024; 53 yrs, 1972 to 2024.*

<table>
<thead>
<tr>
<th width="2000" align="left"></th>
<th width="2000" align="left">Background level</th>
<th width="2000" align="left">Year</th>
<th width="2000" align="left">Stand disaggregation</th>
<th width="2000" align="left">No disaggregation</th>
<th width="2000" align="left">Threshold rule</th>
<th width="2000" align="left">13 yrs</th>
<th width="2000" align="left">30 yrs</th>
<th width="2000" align="left">53 yrs</th>
</tr>
</thead>
<tbody>
<tr><td align="left">1990</td><td align="left">61.0</td><td align="left">70.5</td><td align="left">70.5</td><td align="left">70.5</td><td align="left">70.5</td><td align="left">70.5</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1991</td><td align="left">51.0</td><td align="left">84.4</td><td align="left">84.4</td><td align="left">84.4</td><td align="left">84.4</td><td align="left">84.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1992</td><td align="left">62.0</td><td align="left">48.8</td><td align="left">48.8</td><td align="left">48.8</td><td align="left">48.8</td><td align="left">48.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1993</td><td align="left">74.0</td><td align="left">150.7</td><td align="left">150.7</td><td align="left">150.7</td><td align="left">150.7</td><td align="left">150.7</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1994</td><td align="left">64.0</td><td align="left">128.0</td><td align="left">128.0</td><td align="left">128.0</td><td align="left">128.0</td><td align="left">128.0</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1995</td><td align="left">73.0</td><td align="left">343.1</td><td align="left">343.1</td><td align="left">343.1</td><td align="left">158.9</td><td align="left">138.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1996</td><td align="left">62.0</td><td align="left">90.8</td><td align="left">90.8</td><td align="left">90.8</td><td align="left">90.8</td><td align="left">90.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1997</td><td align="left">59.0</td><td align="left">40.4</td><td align="left">40.4</td><td align="left">40.4</td><td align="left">40.4</td><td align="left">40.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1998</td><td align="left">51.0</td><td align="left">225.2</td><td align="left">225.2</td><td align="left">225.2</td><td align="left">123.9</td><td align="left">106.5</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">1999</td><td align="left">55.0</td><td align="left">107.9</td><td align="left">107.9</td><td align="left">107.9</td><td align="left">107.9</td><td align="left">107.9</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2000</td><td align="left">62.0</td><td align="left">47.0</td><td align="left">47.0</td><td align="left">47.0</td><td align="left">47.0</td><td align="left">47.0</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2001</td><td align="left">47.0</td><td align="left">53.4</td><td align="left">53.4</td><td align="left">53.4</td><td align="left">53.4</td><td align="left">53.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2002</td><td align="left">79.0</td><td align="left">195.8</td><td align="left">195.8</td><td align="left">195.8</td><td align="left">195.8</td><td align="left">195.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2003</td><td align="left">76.0</td><td align="left">169.6</td><td align="left">169.6</td><td align="left">169.6</td><td align="left">169.6</td><td align="left">169.6</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2004</td><td align="left">75.0</td><td align="left">210.4</td><td align="left">210.4</td><td align="left">210.4</td><td align="left">210.4</td><td align="left">210.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2005</td><td align="left">81.0</td><td align="left">167.6</td><td align="left">167.6</td><td align="left">167.6</td><td align="left">167.6</td><td align="left">167.6</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2006</td><td align="left">60.0</td><td align="left">162.2</td><td align="left">162.2</td><td align="left">162.2</td><td align="left">162.2</td><td align="left">162.2</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2007</td><td align="left">58.0</td><td align="left">176.3</td><td align="left">176.3</td><td align="left">176.3</td><td align="left">176.3</td><td align="left">176.3</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2008</td><td align="left">46.0</td><td align="left">114.4</td><td align="left">114.4</td><td align="left">114.4</td><td align="left">114.4</td><td align="left">114.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2009</td><td align="left">14.0</td><td align="left">69.4</td><td align="left">69.4</td><td align="left">69.4</td><td align="left">69.4</td><td align="left">69.4</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2010</td><td align="left">41.0</td><td align="left">188.2</td><td align="left">188.2</td><td align="left">188.2</td><td align="left">188.2</td><td align="left">188.2</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2011</td><td align="left">40.0</td><td align="left">158.9</td><td align="left">158.9</td><td align="left">158.9</td><td align="left">158.9</td><td align="left">158.9</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2012</td><td align="left">26.0</td><td align="left">142.5</td><td align="left">142.5</td><td align="left">142.5</td><td align="left">142.5</td><td align="left">142.5</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2013</td><td align="left">28.0</td><td align="left">81.0</td><td align="left">81.0</td><td align="left">81.0</td><td align="left">81.0</td><td align="left">81.0</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2014</td><td align="left">6.4</td><td align="left">241.1</td><td align="left">241.1</td><td align="left">241.1</td><td align="left">95.2</td><td align="left">74.0</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2015</td><td align="left">42.0</td><td align="left">325.2</td><td align="left">325.2</td><td align="left">325.2</td><td align="left">124.8</td><td align="left">105.1</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2016</td><td align="left">26.0</td><td align="left">114.6</td><td align="left">114.6</td><td align="left">114.6</td><td align="left">114.6</td><td align="left">114.6</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2017</td><td align="left">19.0</td><td align="left">247.0</td><td align="left">247.0</td><td align="left">247.0</td><td align="left">247.0</td><td align="left">108.7</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2018</td><td align="left">24.0</td><td align="left">219.9</td><td align="left">219.9</td><td align="left">219.9</td><td align="left">219.9</td><td align="left">102.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2019</td><td align="left">16.0</td><td align="left">95.8</td><td align="left">95.8</td><td align="left">95.8</td><td align="left">95.8</td><td align="left">95.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2020</td><td align="left">26.0</td><td align="left">−21.8</td><td align="left">−21.8</td><td align="left">−21.8</td><td align="left">−21.8</td><td align="left">−21.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2021</td><td align="left">14.0</td><td align="left">305.1</td><td align="left">305.1</td><td align="left">305.1</td><td align="left">104.0</td><td align="left">82.5</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2022</td><td align="left">46.0</td><td align="left">91.2</td><td align="left">91.2</td><td align="left">91.2</td><td align="left">91.2</td><td align="left">91.2</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2023</td><td align="left">−8.7</td><td align="left">1096.1</td><td align="left">−8.7</td><td align="left">174.4</td><td align="left">85.1</td><td align="left">62.8</td><td align="left"></td><td align="left"></td></tr>
<tr><td align="left">2024</td><td align="left">4.3</td><td align="left">374.4</td><td align="left">374.4</td><td align="left">374.4</td><td align="left">94.4</td><td align="left">73.0</td><td align="left"></td><td align="left"></td></tr>
</tbody>
</table>

*Tab. 6 Spread of Canada’s annual net emissions under four methods of disaggregating natural disturbance using the Tier 1 natural disturbance series (alongside Canada’s reported total under stand disaggregation) and exceedances above the five-year emissions baseline, 1990 to 2024 (Mt CO2e). Disturbance baseline, burned-area record length ending in 2024 behind each test; emissions baseline, mean net emissions of the five years before a reporting period. Reporting period, 2020 to 2024, or each of the six five-year periods from 1995 to 2024.*

<table>
<thead>
<tr>
<th width="2000" align="left">Measure</th>
<th width="2000" align="left">Disturbance baseline</th>
<th width="2000" align="left">Stand disaggregation</th>
<th width="2000" align="left">No disaggregation</th>
<th width="2000" align="left">Threshold rule</th>
<th width="2000" align="left">Background level</th>
</tr>
</thead>
<tbody>
<tr><td align="left">Years excluded</td><td align="left">13 years</td><td align="left">By stand</td><td align="left">0</td><td align="left">1</td><td align="left">1</td></tr>
<tr><td align="left">30 years</td><td align="left">By stand</td><td align="left">0</td><td align="left">1</td><td align="left">7</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">By stand</td><td align="left">0</td><td align="left">1</td><td align="left">9</td><td align="left"></td></tr>
<tr><td align="left">Mean net emissions</td><td align="left">13 years</td><td align="left">44.6</td><td align="left">180.4</td><td align="left">148.9</td><td align="left">154.1</td></tr>
<tr><td align="left">30 years</td><td align="left">44.6</td><td align="left">180.4</td><td align="left">148.9</td><td align="left">119.7</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">44.6</td><td align="left">180.4</td><td align="left">148.9</td><td align="left">108.3</td><td align="left"></td></tr>
<tr><td align="left">Standard deviation</td><td align="left">13 years</td><td align="left">24.0</td><td align="left">183.9</td><td align="left">95.9</td><td align="left">92.0</td></tr>
<tr><td align="left">30 years</td><td align="left">24.0</td><td align="left">183.9</td><td align="left">95.9</td><td align="left">57.7</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">24.0</td><td align="left">183.9</td><td align="left">95.9</td><td align="left">50.9</td><td align="left"></td></tr>
<tr><td align="left">Coefficient of variation</td><td align="left">13 years</td><td align="left">0.54</td><td align="left">1.02</td><td align="left">0.64</td><td align="left">0.60</td></tr>
<tr><td align="left">30 years</td><td align="left">0.54</td><td align="left">1.02</td><td align="left">0.64</td><td align="left">0.48</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">0.54</td><td align="left">1.02</td><td align="left">0.64</td><td align="left">0.47</td><td align="left"></td></tr>
<tr><td align="left">Emissions baseline, mean of 2015 to 2019</td><td align="left">13 years</td><td align="left">25.4</td><td align="left">200.5</td><td align="left">200.5</td><td align="left">200.5</td></tr>
<tr><td align="left">30 years</td><td align="left">25.4</td><td align="left">200.5</td><td align="left">200.5</td><td align="left">160.4</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">25.4</td><td align="left">200.5</td><td align="left">200.5</td><td align="left">105.4</td><td align="left"></td></tr>
<tr><td align="left">Years above the emissions baseline, 2020 to 2024</td><td align="left">13 years</td><td align="left">2</td><td align="left">3</td><td align="left">2</td><td align="left">2</td></tr>
<tr><td align="left">30 years</td><td align="left">2</td><td align="left">3</td><td align="left">2</td><td align="left">0</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">2</td><td align="left">3</td><td align="left">2</td><td align="left">0</td><td align="left"></td></tr>
<tr><td align="left">Net emissions above the emissions baseline, 2020 to 2024</td><td align="left">13 years</td><td align="left">21.2</td><td align="left">1,174.0</td><td align="left">278.5</td><td align="left">278.5</td></tr>
<tr><td align="left">30 years</td><td align="left">21.2</td><td align="left">1,174.0</td><td align="left">278.5</td><td align="left">0.0</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">21.2</td><td align="left">1,174.0</td><td align="left">278.5</td><td align="left">0.0</td><td align="left"></td></tr>
<tr><td align="left">Net emissions below the emissions baseline, 2020 to 2024</td><td align="left">13 years</td><td align="left">66.6</td><td align="left">331.6</td><td align="left">540.8</td><td align="left">357.8</td></tr>
<tr><td align="left">30 years</td><td align="left">66.6</td><td align="left">331.6</td><td align="left">540.8</td><td align="left">449.2</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">66.6</td><td align="left">331.6</td><td align="left">540.8</td><td align="left">239.5</td><td align="left"></td></tr>
<tr><td align="left">Above divided by below, 2020 to 2024</td><td align="left">13 years</td><td align="left">0.32</td><td align="left">3.54</td><td align="left">0.51</td><td align="left">0.78</td></tr>
<tr><td align="left">30 years</td><td align="left">0.32</td><td align="left">3.54</td><td align="left">0.51</td><td align="left">0.00</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">0.32</td><td align="left">3.54</td><td align="left">0.51</td><td align="left">0.00</td><td align="left"></td></tr>
<tr><td align="left">Mean emissions baseline, 1995 to 2024</td><td align="left">13 years</td><td align="left">49.3</td><td align="left">149.0</td><td align="left">149.0</td><td align="left">149.0</td></tr>
<tr><td align="left">30 years</td><td align="left">49.3</td><td align="left">149.0</td><td align="left">149.0</td><td align="left">127.9</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">49.3</td><td align="left">149.0</td><td align="left">149.0</td><td align="left">116.8</td><td align="left"></td></tr>
<tr><td align="left">Years above the emissions baseline, 1995 to 2024</td><td align="left">13 years</td><td align="left">9</td><td align="left">19</td><td align="left">18</td><td align="left">18</td></tr>
<tr><td align="left">30 years</td><td align="left">9</td><td align="left">19</td><td align="left">18</td><td align="left">14</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">9</td><td align="left">19</td><td align="left">18</td><td align="left">12</td><td align="left"></td></tr>
<tr><td align="left">Net emissions above the emissions baseline, 1995 to 2024</td><td align="left">13 years</td><td align="left">110.7</td><td align="left">2,236.4</td><td align="left">1,340.8</td><td align="left">1,340.8</td></tr>
<tr><td align="left">30 years</td><td align="left">110.7</td><td align="left">2,236.4</td><td align="left">1,340.8</td><td align="left">740.5</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">110.7</td><td align="left">2,236.4</td><td align="left">1,340.8</td><td align="left">524.8</td><td align="left"></td></tr>
<tr><td align="left">Net emissions below the emissions baseline, 1995 to 2024</td><td align="left">13 years</td><td align="left">341.1</td><td align="left">873.8</td><td align="left">1,083.0</td><td align="left">899.9</td></tr>
<tr><td align="left">30 years</td><td align="left">341.1</td><td align="left">873.8</td><td align="left">1,083.0</td><td align="left">869.9</td><td align="left"></td></tr>
<tr><td align="left">53 years</td><td align="left">341.1</td><td align="left">873.8</td><td align="left">1,083.0</td><td align="left">719.5</td><td align="left"></td></tr>
</tbody>
</table>

![Fig. 4](03.outputs/PNG/fig-baselines.png)

*Fig. 4 Burned area and annual net emissions across disturbance baselines of 13, 30, and 53 years for Canada. (a) Burned area from 1972 to 2024, with bands showing one and two SD around the background level, dashed lines showing each test’s mean + 2 × SD cutoff, and red points marking years above the background level’s mean + 2 × SD (filled from 1990); and (b) net emissions of 2020 to 2024 against the emissions baseline of 2015 to 2019. SD, standard deviation.*
