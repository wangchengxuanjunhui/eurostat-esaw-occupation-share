> **Submission version (v0.2).** Prepared for Industrial Health, 23 December 2026. Unstructured abstract (195 words), 6 keywords, Industrial Health section headings, numeric citations in order of first citation, 6 tables, 4 figure legends and supplementary Table S1. Descriptive ecological analysis of published aggregate statistics with an employment-share benchmark; no causal claims and no hypothesis testing.

# Occupational group composition of recorded fatal and non-fatal occupational injuries in 31 European countries, 2008–2024: a descriptive ecological analysis with an employment-share benchmark

**Running title:** OCCUPATIONAL GROUP SHARE OF WORK INJURIES

**Authors and affiliations:** Chengxuan WANG1)

1) School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

The occupational distribution of recorded injuries in Europe is not well described. We analysed Eurostat European Statistics on Accidents at Work data (hsw_mi05, ISCO-88 major groups, NACE A–C–N) covering 31 countries, 2008–2024, and compared accident shares with labour force survey employment shares (lfsa_egais). The main indicator was the manual occupational group (ISCO7-9) share among nine categories in country-years with coverage of at least 0.95, excluding 2011 and 2020. In 2024, main samples comprised 29 countries for non-fatal accidents (D_GE4) and 18 for fatal accidents (FAT, at least 20 fatal accidents). The median ISCO7-9 accident share was 0.7035 for D_GE4 and 0.7740 for FAT, compared with median employment shares of 0.2787 and 0.2611. The median accident-to-employment share ratio was 2.45 (29 of 29 countries above 1) for D_GE4 and 2.74 (18 of 18 above 1) for FAT. Between 2008 and 2024, the D_GE4 median fell from 0.7755 to 0.7035 (17 of 19 paired countries decreasing), while the FAT median showed no monotonic trend. In 18 paired country-years in 2024, the FAT share exceeded the D_GE4 share by a median 0.0801. Manual groups accounted for most recorded injuries, and exceeded their employment share in every main-sample country.

**Key words:** Occupational injuries, Accidents at work, Occupation, ISCO, Cross-country comparison, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. Which occupational groups carry the largest share of recorded injuries is a recurring question for prevention policy, because occupational classification is available in most national surveillance systems while exposure measurement is not. Recorded accident counts alone, however, mix differences in injury occurrence with differences in the number of people employed in each occupational group.

National occupational injury statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents causing at least four completed calendar days of absence and fatal accidents, and includes the occupational group of the injured person according to the International Standard Classification of Occupations (ISCO) [2,3]. Eurostat publishes aggregate ESAW tables by ISCO major group for 31 countries from 2008 onward [2]. Existing European descriptions of occupational injury by occupation come either from self-reported labour force surveys, which report the share of workers reporting an accident in the past 12 months by occupational group at European Union level [4], or from single-country and sector studies. In Germany, a population-wide survey found higher odds of occupational injury among agricultural, technical, skilled service, manual and unskilled occupations than among managers and professionals [5]. In France, physical job demands were associated with injury risk, with a stronger gradient among older workers [6]. In agriculture, comparisons of Eurostat and national statistics documented variation in the recorded counts of accidents [7].

Comparing the occupational composition of recorded accidents with the occupational composition of employment provides a descriptive benchmark: a group whose share of recorded accidents exceeds its share of employment is over-represented in the recorded accident composition, although the ratio does not equal a per-worker injury rate [8]. Such a benchmark has not been reported for the Eurostat ESAW occupational tables.

Measurement features of ESAW limit direct comparison of counts across countries. The reliability and validity of ESAW variable coding have been questioned [9], and under-reporting of non-fatal injuries has been shown to vary with reporting conditions and with precarious employment across occupations [10,11]. Cross-country studies of European accident rates have related heterogeneity to production systems, economic conditions and working conditions [12,13]. National occupational health studies have reported the distribution of non-fatal occupational accidents in Brunei Darussalam [14], accident risk factors in Japanese agricultural enterprises [15], and disparities in work-related fatal injuries across worker groups in Korea [16]. Analyses of ESAW data for construction sites have profiled accident characteristics within one sector [17]. These studies describe occupational injury occurrence, risk factors or single-sector distributions, while the occupational group composition of recorded fatal and non-fatal accidents across European countries, benchmarked against employment composition, has not been described.

The present study describes the occupational group composition of recorded occupational injuries in 31 European countries during 2008–2024. It asked: (i) what share of recorded non-fatal and fatal accidents occurred in manual occupational groups (ISCO7-9); (ii) how this composition differed across countries and years; (iii) how the accident share compared with the employment share in the same country-years; (iv) whether the fatal accident composition differed from the non-fatal composition within the same country-year; and (v) how the composition was sensitive to coverage, minimum fatal counts and break-in-series years. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data sources and indicators

The analysis used two published aggregate datasets from Eurostat, the statistical office of the European Union. The first was `hsw_mi05` (Accidents at work by ISCO, NACE Rev. 2 activity A, C–N, DOI 10.2908/HSW_MI05), last updated on September 25, 2026 [2]. The definitions and recording rules follow the ESAW summary methodology [3]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 23, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The queries used counts in `unit = NR`, the only available activity aggregate (`nace_r2 = A_C-N`), which covers agriculture, industry and construction (excluding mining) and market services, and three severity categories: total accidents (`TOTAL`), non-fatal accidents with at least four completed calendar days of absence (`D_GE4`) and fatal accidents (`FAT`). Occupational categories were taken from the 14-category `isco88` dimension: total, non-manual workers (`ISCO1-5`), manual workers (`ISCO7-9`), the nine major groups `ISCO1` to `ISCO9`, armed forces (`ISCO0`) and unknown occupation (`UNK`). The nine major groups are: ISCO1 legislators, senior officials and managers; ISCO2 professionals; ISCO3 technicians and associate professionals; ISCO4 clerks; ISCO5 service workers and shop and market sales workers; ISCO6 skilled agricultural and fishery workers; ISCO7 craft and related trades workers; ISCO8 plant and machine operators and assemblers; and ISCO9 elementary occupations. The dataset contains no age dimension and no sex dimension, so age and sex stratification was not possible.

The second dataset was the Eurostat Labour Force Survey (LFS) table `lfsa_egais` (employed persons by sex, age, employment status and occupation) for 2008–2024, extracted from the same dissemination API on December 23, 2026 [8]. The query used `unit = THS_PER`, `sex = T`, `age = Y15-74`, `wstatus = EMP`, `freq = A` and the nine ISCO major groups (`OC1` to `OC9`), which map one-to-one to ISCO1–ISCO9 in `hsw_mi05`. LFS data covered 522 country-years and matched all 515 ESAW country-years; the United Kingdom was absent from both datasets in 2020–2024. The LFS measures nationally representative self-reported employment among persons aged 15–74 across all industries, whereas `hsw_mi05` is restricted to NACE A and C–N; the two sources therefore do not describe identical populations.

The main indicator was the share of manual occupational groups, defined as the sum of ISCO7, ISCO8 and ISCO9 counts divided by the sum of the nine occupational categories:

$$\text{ISCO7-9 accident share} = \frac{ISCO7 + ISCO8 + ISCO9}{ISCO1 + ISCO2 + ISCO3 + ISCO4 + ISCO5 + ISCO6 + ISCO7 + ISCO8 + ISCO9}$$

Secondary indicators were the ISCO1-5 share (ISCO1-5 divided by the nine occupational categories), the share of each of the nine categories, and the within-country-year difference between the FAT share and the D_GE4 share. The employment share of a group was defined analogously from LFS `lfsa_egais` counts with the nine occupational categories as the denominator:

$$\text{ISCO7-9 employment share} = \frac{\text{LFS OC7} + \text{LFS OC8} + \text{LFS OC9}}{\sum_{k=1}^{9} \text{LFS OC}_k}$$

The accident-to-employment share ratio was the accident share divided by the employment share in the same country-year:

$$\text{Accident-to-employment share ratio} = \frac{\text{ISCO7-9 accident share}}{\text{ISCO7-9 employment share}}$$

A ratio above 1 indicates that a group's share of recorded accidents exceeds its share of employment in that country-year. The ratio is a composition benchmark and not a per-worker injury rate. The complementary ratio for ISCO1-5 was calculated for comparison.

The percentage unit `PC` provided by Eurostat divides by total accidents including unknown occupation, whereas the main share divides by the nine-category sum. `PC` values were used only as a consistency check of the count-based shares and were not substituted for the main denominator. In 2024, the PC-based ISCO7-9 share matched the count-based share across 30 countries (median absolute difference 0.0000, maximum 0.0001, Spearman correlation 1.0000).

### 2.2 Sample construction and definitions

The coverage ratio was defined as the sum of the nine occupational categories divided by the severity-specific total count. A country-year was considered valid for calculating composition shares when the sum of the nine occupational categories was greater than zero. Country-years with a reported total but no count in any of the nine categories (all counts coded as unknown) were excluded from share calculations.

The main sample was restricted to valid country-years with a coverage ratio of at least 0.95 and excluded 2011 and 2020, because both years were full-table break-in-series years (2011: 31 countries, 1,302 cells flagged; 2020: 28 countries, 1,176 cells flagged with `b`). Twelve other country-years carried partial break flags; they were retained in the main sample, and a sensitivity analysis excluded all 71 break-flagged country-years. The main sample for fatal accidents additionally required a minimum of 20 fatal accidents (nine-category sum) in the country-year. In 2024 the main sample comprised 29 countries for D_GE4 and 18 countries for FAT. Country-years in 2011 and 2020 were reported separately, and coverage thresholds from 0.80 to 0.99 were examined as sensitivity analyses. The employment-share analysis used the same country-year restrictions, with LFS employment shares matched to the accident panel by country and year. Table S1 provides the complete country-year table of counts, coverage ratios, unknown-occupation shares, inclusion flags and the accident-to-employment share ratios.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), with the number of country-years contributing (n). Annual medians were tabulated for all years and pooled across 2008–2024, with 2011 and 2020 reported separately. Countries with qualifying data in both 2008 and 2024 were compared as a paired set, and the median within-country difference and the number of countries with an increase or decrease were reported.

Within-country-year differences between the FAT share and the D_GE4 share were calculated for country-years in which both severity categories met the sample criteria (D_GE4 coverage of at least 0.95 and FAT coverage of at least 0.95 with at least 20 fatal accidents), and the median difference and the number of country-years with a higher FAT share were reported by year. The same paired country-years were used to compare the accident-to-employment share ratio between FAT and D_GE4.

Uncertainty of the medians was summarised with 95% percentile confidence intervals from a country-cluster bootstrap (B = 2,000; seed 20261223). For cross-sectional 2024 estimates each country was one cluster. For pooled 2008–2024 estimates each country was a cluster containing all its qualifying years, and whole countries were resampled to preserve within-country correlation. The same procedure was applied to paired within-country differences and 2008–2024 changes, resampling only countries with a pair. Confidence intervals describe the precision of the descriptive medians and were not used for hypothesis tests.

For the employment comparison, the median accident share, median employment share and median accident-to-employment share ratio were reported for 2024 and for the pooled main sample. Country-equal-weight medians (median of country-specific medians) were reported alongside pooled country-year medians. The 2008–2024 change in the ratio was decomposed arithmetically into the change in the accident share and the change in the employment share without causal interpretation.

Sensitivity analyses covered the minimum fatal count threshold (0, 5, 10, 20, 50 and 100 fatal accidents in 2024), the coverage threshold (0.80, 0.90, 0.95, 0.98 and 0.99), exclusion of break years and of all break-flagged country-years, and the Spearman rank correlation between the coverage ratio and the ISCO7-9 share across all valid country-years. For the accident-to-employment ratio, sensitivity analyses used total employment (including occupational categories outside ISCO1–ISCO9) as the employment-share denominator, excluded all break-flagged country-years, included the break years, and varied the 2024 coverage threshold (0.90, 0.95, 0.98). Because the data are annual aggregates, these correlations and ratios describe ecological associations only. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid occupational distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 29 countries for D_GE4 and 18 countries for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of occupations, the proportion of accidents coded as unknown occupation, break-in-series flags, small fatal accident counts, changes in reporting practice over time, ecological confounding by employment structure and industry composition, and the different population and industry coverage of the LFS employment denominator relative to ESAW. Fatal country-specific shares were not ranked for countries with fewer than 20 fatal accidents in the country-year. Missing values were not imputed. The study is reported in line with the STROBE statement [18].

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 17 years = 527 potential cells. A D_GE4 total was reported in 515 country-years and a FAT total in 512; the nine occupational categories summed to more than zero in 502 country-years for D_GE4 and 495 for FAT, yielding a valid occupational composition. For D_GE4, 13 country-years with a reported total had all counts coded as unknown occupation (Finland 2008, 2009, 2010 and 2012; Iceland 2014–2019; Luxembourg 2012–2014); for FAT there were 17 such country-years, additionally including Belgium 2012 and the Netherlands 2008, 2009 and 2010. LFS employment data covered 522 country-years and matched all 515 ESAW country-years; the United Kingdom was missing from both datasets in 2020–2024. The median ratio of the nine-category employment sum to total LFS employment was 0.9927 (range 0.9492–0.9995).

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio had a median of 0.9977 (Q1 0.9788; Q3 1.0000), was at least 0.90 in 88.54% of valid country-years and at least 0.95 in 82.52%. For FAT, the median coverage ratio was 1.0000 (Q1 0.9747; Q3 1.0000) and coverage was at least 0.95 in 78.91% of valid country-years. The unknown occupation share had a median of 0.17% (Q3 1.93%) for D_GE4 and 0% (Q3 2.17%) for FAT.

A break-in-series flag was present in 71 country-years, including 31 countries in 2011 and 28 countries in 2020; the remaining 12 country-years carried partial flags (Belgium 2014, Germany 2017, Greece 2014 and 2023, Spain 2013 and 2019, France 2014, 2017 and 2022, the Netherlands 2014, Norway 2014 and 2023). The two full-table break years were excluded from the main sample, while the 12 partially flagged country-years were retained; excluding all 71 flagged country-years changed the pooled median D_GE4 share from 0.7232 to 0.7246 and the pooled FAT median from 0.7625 to 0.7619 (Table 6). In 2024, the nine-category FAT count had a median of 34.0 fatal accidents; it was below 20 in eight countries (Cyprus, Estonia, Iceland, Luxembourg, Malta, Norway, Slovenia and Slovakia) and below 10 in four (Cyprus, Iceland, Luxembourg and Malta). The 2024 D_GE4 coverage ratio for France was 0.7192 (unknown share 28.08%), so France was excluded from the main sample. In 2024, the main sample comprised 29 countries for D_GE4 and 18 countries for FAT with at least 20 fatal accidents; the country-year inclusion flags are listed in Table S1.

### 3.2 Occupational group composition in 2024

Table 2 shows the 2024 cross-section. Among all 30 valid countries, the median ISCO7-9 share was 0.7033 (IQR 0.6646–0.7364) for D_GE4 and 0.7836 (IQR 0.7105–0.8070) for FAT, while the median ISCO1-5 share was 0.2670 (IQR 0.2301–0.3035) for D_GE4 and 0.1589 (IQR 0.1176–0.2059) for FAT. In the main sample, the 2024 median ISCO7-9 share was 0.7035 (n = 29; IQR 0.6646–0.7440; bootstrap 95% CI 0.6748–0.7349) for D_GE4 and 0.7740 (n = 18; IQR 0.7000–0.8026; bootstrap 95% CI 0.7219–0.8048) for FAT; the corresponding ISCO1-5 medians were 0.2667 (IQR 0.2301–0.3061) and 0.1533 (IQR 0.1199–0.1905).

Country-specific D_GE4 shares in 2024 ranged from 0.5031 in the Netherlands and 0.6050 in Ireland to 0.7890 in Luxembourg and 0.7941 in Iceland (bottom three: Netherlands 0.5031, Ireland 0.6050, Croatia 0.6129; top three: Hungary 0.7656, Luxembourg 0.7890, Iceland 0.7941). For FAT in the main sample, the lowest country-specific shares were in Austria (0.3789), Finland (0.6250) and Switzerland (0.6444), and the highest in Spain (0.8311), Romania (0.8514) and Greece (0.9630); these extremes are restricted to countries with at least 20 fatal accidents, and no country-level fatal ranking is made for countries below that threshold.

Table 2 Panel B shows the nine-category median shares for all 30 valid countries in 2024. For D_GE4, the largest median shares were in ISCO7 craft and related trades workers (0.2865), ISCO9 elementary occupations (0.2009) and ISCO8 plant and machine operators and assemblers (0.1819). For FAT, the largest were in ISCO8 plant and machine operators and assemblers (0.2801), ISCO7 craft and related trades workers (0.2697) and ISCO9 elementary occupations (0.1947). The median shares of ISCO4 clerks (0.0165 vs 0.0574), ISCO5 service workers and shop and market sales workers (0.0316 vs 0.1210) and ISCO2 professionals (0.0041 vs 0.0127) were lower for FAT than for D_GE4, whereas ISCO8 plant and machine operators (0.2801 vs 0.1819) and ISCO6 skilled agricultural and fishery workers (0.0515 vs 0.0220) were higher.

### 3.3 Comparison with employment composition in 2024

Table 5 summarises the employment-share benchmark. In the 2024 main sample, the median ISCO7-9 employment share was 0.2787 (IQR 0.2182–0.3190) for D_GE4, compared with the median accident share of 0.7035. The median accident-to-employment share ratio was 2.4495 (IQR 2.2616–3.0053; bootstrap 95% CI 2.2830–2.8218; range 1.7783 in Romania to 5.7282 in Luxembourg), and the ratio exceeded 1 in all 29 countries. For FAT, the median employment share was 0.2611 (IQR 0.2349–0.3056) and the median ratio was 2.7367 (IQR 2.3840–3.3314; bootstrap 95% CI 2.4069–3.3314; range 1.5623 in Austria to 4.4251 in Sweden), with the ratio above 1 in all 18 countries.

The complementary ISCO1-5 ratio was below 1 in every main-sample country. In 2024, the median ISCO1-5 employment share was 0.6939, the accident share 0.2667 and the accident-to-employment share ratio 0.3719 (IQR 0.3328–0.4596; range 0.2233–0.5830; 29 of 29 countries below 1) for D_GE4. For FAT, the corresponding values were an employment share of 0.6805, an accident share of 0.1533 and a ratio of 0.2379 (IQR 0.1708–0.2695; range 0.0000–0.5766; 18 of 18 countries below 1).

### 3.4 Annual trends and paired 2008–2024 comparisons

Table 3 shows the annual ISCO7-9 accident share, employment share and accident-to-employment share ratio in the main sample. For D_GE4, the median accident share was 0.7755 (n = 21; IQR 0.7552–0.8133) in 2008, 0.7400 in 2009 (n = 22), 0.7397 in 2010 (n = 21), 0.7249 in 2012 (n = 23), 0.7256 in 2015 (n = 25), 0.7140 in 2018 (n = 26), 0.7192 in 2021 (n = 28) and 0.7035 in 2024 (n = 29; IQR 0.6646–0.7440). In the separately reported break years, the main-sample D_GE4 median was 0.7426 (n = 23) in 2011 and 0.7248 (n = 28) in 2020. The annual median accident-to-employment share ratio rose from 2.1547 (n = 21) in 2008 to 2.4495 (n = 29) in 2024.

For FAT, the main-sample median accident share was 0.7780 (n = 18; IQR 0.7113–0.8248) in 2008, 0.7517 in 2012 (n = 20), 0.7305 in 2015 (n = 21), 0.7419 in 2019 (n = 21), 0.7879 in 2023 (n = 19) and 0.7740 in 2024 (n = 18; IQR 0.7000–0.8026). The separately reported FAT median was 0.7755 (n = 19) in 2011 and 0.7778 (n = 19) in 2020. The annual median FAT ratio was 2.0317 (n = 18) in 2008 and 2.7367 (n = 18) in 2024.

Among the 19 countries with qualifying D_GE4 data in both 2008 and 2024, the country-specific median ISCO7-9 accident share fell from 0.7766 to 0.7164, the median within-country change was −0.0652 (bootstrap 95% CI −0.1181 to −0.0457), and 17 of 19 countries recorded a decrease. The median employment share fell from 0.3556 to 0.2797 (median change −0.0727), and the median accident-to-employment share ratio rose from 2.0946 to 2.3848 (median change +0.3288; IQR 0.1235–0.4103; bootstrap 95% CI 0.1498–0.4103; 17 countries increased and 2 decreased). Among the 12 countries with qualifying FAT data in both years, the median accident share was 0.7847 in 2008 and 0.7941 in 2024, the median within-country change was −0.0067 (bootstrap 95% CI −0.0615 to 0.0595), and five countries increased while seven decreased. The median employment share fell from 0.3687 to 0.2927 (median change −0.0655), and the median FAT ratio rose from 2.1719 to 2.5783 (median change +0.4467; IQR 0.1251–0.5684; bootstrap 95% CI 0.1477–0.5797; 11 countries increased and 1 decreased). These paired changes are arithmetic decompositions only.

Across the pooled main sample (2008–2024, excluding 2011 and 2020), the D_GE4 median accident-to-employment share ratio was 2.3619 (IQR 2.1272–2.8754; range 1.7469 in Bulgaria to 5.7282 in Luxembourg; bootstrap 95% CI 2.2044–2.7135) across 374 country-years in 31 countries, with a median accident share of 0.7232 and a median employment share of 0.2975; the country-equal-weight median ratio was 2.4742, and all 374 country-year ratios exceeded 1. For FAT with at least 20 fatal accidents, the pooled median ratio was 2.4133 (IQR 2.1345–2.8691; range 1.0807 in Ireland to 4.4251 in Sweden; bootstrap 95% CI 2.2495–2.7068) across 290 country-years in 27 countries, with a median accident share of 0.7625 and a median employment share of 0.3091; the country-equal-weight median ratio was 2.4321, and all 290 country-year ratios exceeded 1.

### 3.5 Fatal versus non-fatal composition within country-years

Table 4 shows the within-country-year difference between the FAT share and the D_GE4 share, using the same main-sample rule for both severities (FAT at least 20 fatal accidents). Across all 15 years with paired data, the median difference was positive, ranging from +0.0131 in 2009 (17 pairs; 9 with a higher FAT share) to +0.0801 in 2024 (18 pairs; 14 with a higher FAT share), and the FAT share was higher in 9 to 16 of the paired country-years in each year. Across all 273 paired country-years, the median difference was +0.0458, with a higher FAT share in 195 pairs. In 2024, the median difference was +0.0801 (IQR 0.0137–0.1121; bootstrap 95% CI 0.0175–0.1092; 14 with a higher FAT share and 4 with a lower FAT share). For comparison, across all 30 valid country-years in 2024 (without the minimum fatal count rule) the median difference was also +0.0801, with 23 having a higher FAT share.

The same paired country-years were used to compare the accident-to-employment share ratio between severities. In 2024 (18 pairs), the median FAT minus D_GE4 ratio difference was +0.2739 (IQR +0.0307 to +0.3993), with a higher FAT ratio in 14 of 18 countries. Across all 273 paired country-years, the median difference was +0.1386 (IQR −0.0265 to +0.3261), with a higher FAT ratio in 195 pairs.

### 3.6 Sensitivity analyses

Table 6 shows the sensitivity analyses. In 2024, with a coverage threshold of 0.95, the median FAT ISCO7-9 share was 0.7857 (n = 25) with no minimum count, 0.7857 (n = 21) at a minimum of 10 fatal accidents, 0.7740 (n = 18) at a minimum of 20, 0.8048 (n = 10) at a minimum of 50 and 0.7942 (n = 6) at a minimum of 100.

Across coverage thresholds from 0.80 to 0.99 in 2024, the D_GE4 median was 0.7035 (n = 29) at thresholds from 0.80 to 0.95 and 0.7115 (n = 23) at 0.99; the FAT median with a minimum of 20 fatal accidents was 0.7740 at thresholds of 0.80, 0.95, 0.98 and 0.99 and 0.7814 (n = 19) at 0.90.

For the pooled sample, excluding 2011 and 2020 gave a median D_GE4 ISCO7-9 share of 0.7232 (n = 374; IQR 0.6763–0.7563; bootstrap 95% CI 0.7001–0.7391); including both break years gave 0.7249 (n = 425; IQR 0.6785–0.7567), and excluding all break-flagged country-years gave 0.7246 (n = 367; IQR 0.6763–0.7566). For FAT with a minimum of 20 fatal accidents, the corresponding values were 0.7625 (n = 290; IQR 0.6923–0.8241; bootstrap 95% CI 0.7193–0.7941), 0.7651 (n = 328; IQR 0.6923–0.8241) and 0.7619 (n = 284; IQR 0.6917–0.8228).

The accident-to-employment share ratio was robust to the employment-share denominator and to the sample restrictions. Using total LFS employment as the denominator, the pooled median ratio was 2.3797 for D_GE4 and 2.4341 for FAT, with a maximum absolute country-year difference of 0.2161 from the nine-category denominator. Excluding all break-flagged country-years gave 2.3474 and 2.4069 across 365 and 283 country-years; including the break years gave 2.3604 and 2.4133 across 425 and 328 country-years. In 2024, coverage thresholds of 0.90, 0.95 and 0.98 gave D_GE4 medians of 2.4495 (n = 29), 2.4495 (n = 29) and 2.4264 (n = 26), and FAT medians of 2.7537 (n = 19), 2.7367 (n = 18) and 2.6656 (n = 16).

The Spearman correlation between the coverage ratio and the ISCO7-9 share across all 502 valid D_GE4 country-years was 0.2283. In 2024, the PC-based ISCO7-9 share, which divides by total accidents including unknown occupation, matched the count-based share across 30 countries (median absolute difference 0.0000, maximum 0.0001, Spearman correlation 1.0000); this is a consistency check between two denominators and does not make them interchangeable.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that manual occupational groups (ISCO7-9) accounted for most recorded occupational injuries: the median ISCO7-9 share in 2024 was 0.7033 across all 30 valid countries for non-fatal accidents and 0.7836 for fatal accidents, and in the main sample the 2024 median was 0.7035 for D_GE4 (29 countries) and 0.7740 for FAT (18 countries). The accident share exceeded the employment share in every main-sample country: the median accident-to-employment share ratio was 2.4495 for D_GE4 (29 of 29 countries above 1) and 2.7367 for FAT (18 of 18 countries above 1), with a pooled median of 2.3619 and 2.4133 across 2008–2024. The fatal composition was more concentrated in manual groups than the non-fatal composition in every year with paired data, with a median within-country-year difference of +0.0801 in 2024 and a higher FAT share in 195 of 273 paired country-years. Between 2008 and 2024, the median D_GE4 accident share declined from 0.7755 to 0.7035 (17 of 19 paired countries decreasing), while the FAT accident share showed no monotonic trend. Because the employment share of ISCO7-9 declined more than the D_GE4 accident share in the paired countries, the accident-to-employment share ratio rose from 2.0946 to 2.3848.

The employment comparison places the recorded accident composition in context. A median ISCO7-9 accident share of about 0.70 corresponds to an employment share of about 0.28, so manual occupational groups are represented in recorded accidents at roughly 2.4 to 2.7 times their share of employment. This pattern is consistent with single-country and survey evidence that manual and physically demanding occupations carry higher injury risks. In Germany, agricultural, technical, skilled service, manual and unskilled occupations had higher odds of occupational injury than managers and professionals [5], and in France physical job demands showed a graded association with injury risk [6]. The European self-reported survey statistics also show higher shares of workers reporting an accident in craft, plant and machine, agricultural and elementary occupational groups [4]. The benchmark nevertheless remains a comparison of two compositions. LFS employment is self-reported, covers all industries and ages 15–74, whereas `hsw_mi05` covers NACE A and C–N only, so sector mix and hours worked cannot be separated from occupational risk. The ratio indicates over-representation in the recorded accident composition and not an injury rate per worker.

The difference between fatal and non-fatal compositions points to a heavier concentration of fatal events in specific groups. In 2024, plant and machine operators (ISCO8) had a higher median share among fatal accidents (0.2801) than among non-fatal accidents (0.1819), and skilled agricultural workers (ISCO6) also had a higher fatal share (0.0515 vs 0.0220). Service workers and shop and market sales workers (ISCO5), clerks (ISCO4) and professionals (ISCO2) accounted for smaller shares of fatal than of non-fatal accidents. The accident-to-employment share ratio was also higher for FAT than for D_GE4 in the same country-year in 2024 (median difference +0.2739; 14 of 18 pairs) and across all 273 paired country-years (+0.1386; 195 pairs higher). These are differences in the composition of recorded accidents only. National studies of fatal occupational injury disparities across worker groups [16] and of fatal accidents within specific sectors [17] report differences that are consistent with such a composition pattern.

The decline in the non-fatal ISCO7-9 accident share between 2008 and 2024 (0.7755 to 0.7035 in the main sample; 17 of 19 paired countries decreasing) was not accompanied by a comparable decline in the fatal share (0.7780 to 0.7740; 5 of 12 countries increasing). The accompanying rise in the accident-to-employment share ratio is an arithmetic consequence of the employment share falling more (from 0.3556 to 0.2797 in the paired countries) than the accident share (from 0.7766 to 0.7164). Several explanations are possible but cannot be distinguished with these data. Changes in reporting and coding practice, changes in the industry and employment composition of the covered economy, and genuine changes in the distribution of non-fatal injuries could each produce these patterns. The coding reliability and validity of ESAW variables have been questioned [9], under-reporting of non-fatal injuries varies across occupations and employment conditions [10,11], and cross-country differences in accident rates have been linked to production and social conditions [12,13]. The decline should therefore be read as a change in the recorded composition rather than as evidence of a change in occupational risk.

Coverage of the occupational variable was high but uneven. The median D_GE4 coverage ratio was 0.9977, yet coverage was below 0.95 in 17.48% of valid country-years, and France in 2024 had an unknown occupation share of 28.08% and was excluded from the main sample. The unknown share and the small fatal counts in many countries also matter: eight countries had fewer than 20 fatal accidents in 2024 and four had fewer than 10, so the FAT composition in those countries is based on small numbers and was not used for country-level ranking. With a minimum FAT count of 20, the 2024 FAT median was 0.7740; across FAT thresholds from 0 to 100, the median ranged from 0.7740 to 0.8048. The pooled D_GE4 median was nearly identical with and without the break years (0.7232 vs 0.7249) and without all break-flagged country-years (0.7246), and the coverage ratio had only a weak positive rank correlation with the ISCO7-9 share (0.2283). The accident-to-employment ratio showed the same stability across employment denominators, break-flag exclusions and coverage thresholds (pooled medians 2.3474–2.3797 for D_GE4 and 2.4069–2.4341 for FAT).

Several aspects of measurement limit what can be concluded. First, ESAW occupational codes reflect national recording practice, and unspecified occupation was not imputed. Second, the activity coverage of `hsw_mi05` is restricted to NACE A–C–N, excludes mining and part of services, and the results cannot be generalised to the whole economy. Third, the dataset has no age and no sex dimension, so the composition cannot be described by demographic group. Fourth, the accident-to-employment share ratio compares two compositions with different population and industry coverage and is not a per-worker risk or incidence rate. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, no trend modelling was performed, and the bootstrap intervals describe precision of medians only. Sixth, the fatal and non-fatal definitions refer to deaths within one year and at least four completed calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity. Seventh, total accidents (`TOTAL`) were not analysed as a separate severity category.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The activity scope is restricted to NACE A–C–N, the age and sex dimensions are absent from `hsw_mi05`, and the occupational classification is limited to the nine ISCO major groups available in the dataset. Coverage of the occupational variable was incomplete in a minority of country-years, the main analysis excluded the full-table break years 2011 and 2020 and country-years below the coverage threshold, partially break-flagged country-years were retained in the main analysis, and the fatal analysis required a minimum of 20 fatal accidents. The employment denominator comes from the LFS and covers all industries and ages 15–74, so the accident-to-employment ratio is a composition benchmark rather than a risk rate. No information on reporting-system quality, hours worked or injury characteristics was included. The analysis was not pre-registered, and STROBE reporting was followed where applicable [18].

### Conclusions

Across 31 European countries in 2008–2024, recorded occupational injuries were concentrated in manual occupational groups, with a median share of about 0.70 for non-fatal accidents in 2024 and higher shares for fatal accidents in every year with paired data. The manual share exceeded the LFS employment share in every main-sample country, with median accident-to-employment share ratios of about 2.45 for non-fatal and 2.74 for fatal accidents. The non-fatal accident share declined between 2008 and 2024 while the fatal share showed no monotonic trend, and the composition differed across countries. Comparisons of recorded occupational injury composition by occupation should report coverage, minimum counts, break years and the employment benchmark on which the shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_mi05) and the Eurostat Labour Force Survey (indicator lfsa_egais); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW table hsw_mi05 (DOI 10.2908/HSW_MI05; last updated September 25, 2026) and Eurostat LFS table lfsa_egais are publicly available from https://ec.europa.eu/eurostat/databrowser/ (accessed December 23, 2026). Analysis scripts, derived country-year datasets (including the full country-year table, Table S1), results, figure-generation code and the exact Eurostat API query definitions (docs/api_queries.md) are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-occupation-share. No individual-level data were used.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with the STROBE statement [18]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction, coverage of the occupational variable, employment denominator and data quality, Eurostat ESAW hsw_mi05 and LFS lfsa_egais, 31 countries, 2008–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 17 years) | 527 |
| D_GE4 country-years with total count reported | 515 |
| Valid D_GE4 country-years (nine occupational categories sum > 0) | 502 |
| FAT country-years with total count reported | 512 |
| Valid FAT country-years (nine occupational categories sum > 0) | 495 |
| D_GE4 coverage ratio, median (Q1–Q3) | 0.9977 (0.9788–1.0000) |
| D_GE4 coverage ratio ≥0.90 / ≥0.95 | 88.54% / 82.52% |
| FAT coverage ratio, median (Q1–Q3) | 1.0000 (0.9747–1.0000) |
| FAT coverage ratio ≥0.95 | 78.91% |
| Unknown occupation share, D_GE4 median / Q3 | 0.17% / 1.93% |
| Unknown occupation share, FAT median / Q3 | 0% / 2.17% |
| Country-years with break-in-series flag (b) | 71 (2011: 31 countries; 2020: 28 countries; partial: 12) |
| 2024 FAT nine-category count, median | 34.0 fatal accidents |
| 2024 FAT count <20 / <10 | 8 countries (CY, EE, IS, LU, MT, NO, SI, SK) / 4 (CY, IS, LU, MT) |
| 2024 D_GE4 coverage ratio for France | 0.7192 (unknown share 28.08%), excluded from main sample |
| LFS employment country-years / matched to ESAW | 522 / 515 (UK 2020–2024 absent from both) |
| Nine-category employment sum / total LFS employment, median (range) | 0.9927 (0.9492–0.9995) |
| 2024 main sample | D_GE4 29 countries; FAT 18 countries |

Coverage ratio = sum of the nine occupational categories divided by the severity-specific total count. Partial break flags: BE 2014, DE 2017, EL 2014 and 2023, ES 2013 and 2019, FR 2014, 2017 and 2022, NL 2014, NO 2014 and 2023. Full country-year inclusion flags and counts are in Table S1.

### Table 2. Occupational group composition in 2024

**Panel A. ISCO7-9 and ISCO1-5 accident shares by sample**

| Sample | Countries, n | ISCO7-9 median | Q1–Q3 | ISCO1-5 median | Q1–Q3 |
|---|---|---|---|---|---|
| D_GE4, all valid | 30 | 0.7033 | 0.6646–0.7364 | 0.2670 | 0.2301–0.3035 |
| FAT, all valid | 30 | 0.7836 | 0.7105–0.8070 | 0.1589 | 0.1176–0.2059 |
| D_GE4, main sample | 29 | 0.7035 | 0.6646–0.7440 | 0.2667 | 0.2301–0.3061 |
| FAT, main sample (≥20 fatal accidents) | 18 | 0.7740 | 0.7000–0.8026 | 0.1533 | 0.1199–0.1905 |

Country-cluster bootstrap 95% CI for the 2024 main-sample ISCO7-9 medians: D_GE4 0.6748–0.7349 (29 countries); FAT 0.7219–0.8048 (18 countries).

**Panel B. Median share of the nine occupational categories, all valid countries in 2024 (n = 30)**

| Occupational category | D_GE4 median | FAT median |
|---|---|---|
| ISCO1 Legislators, senior officials and managers | 0.0123 | 0.0228 |
| ISCO2 Professionals | 0.0127 | 0.0041 |
| ISCO3 Technicians and associate professionals | 0.0407 | 0.0314 |
| ISCO4 Clerks | 0.0574 | 0.0165 |
| ISCO5 Service workers and shop and market sales workers | 0.1210 | 0.0316 |
| ISCO6 Skilled agricultural and fishery workers | 0.0220 | 0.0515 |
| ISCO7 Craft and related trades workers | 0.2865 | 0.2697 |
| ISCO8 Plant and machine operators and assemblers | 0.1819 | 0.2801 |
| ISCO9 Elementary occupations | 0.2009 | 0.1947 |

In 2024, country-specific D_GE4 shares ranged from 0.5031 (Netherlands), 0.6050 (Ireland) and 0.6129 (Croatia) to 0.7656 (Hungary), 0.7890 (Luxembourg) and 0.7941 (Iceland). Among the main-sample FAT countries (≥20 fatal accidents), the lowest country-specific shares were Austria 0.3789, Finland 0.6250 and Switzerland 0.6444; the highest were Spain 0.8311, Romania 0.8514 and Greece 0.9630. Shares are proportions of the nine-category total and are not per-worker risks.

### Table 3. Annual ISCO7-9 accident share, LFS employment share and accident-to-employment share ratio, main sample, 2008–2024

| Year | D_GE4 n | D_GE4 accident share | D_GE4 employment share | D_GE4 ratio median (Q1–Q3) | FAT n | FAT accident share | FAT employment share | FAT ratio median (Q1–Q3) |
|---|---|---|---|---|---|---|---|---|
| 2008 | 21 | 0.7755 | 0.3514 | 2.1547 (2.0119–2.5392) | 18 | 0.7780 | 0.3475 | 2.0317 (1.9245–2.2024) |
| 2009 | 22 | 0.7400 | 0.3350 | 2.2194 (2.1066–2.6035) | 19 | 0.7500 | 0.3230 | 2.2626 (1.9542–2.6393) |
| 2010 | 21 | 0.7397 | 0.3373 | 2.1647 (2.0751–2.4854) | 19 | 0.7826 | 0.3311 | 2.3171 (2.0904–2.8994) |
| 2011 (break year, separate) | 23 | 0.7426 | — | 2.2349 | 19 | 0.7755 | — | 2.4354 |
| 2012 | 23 | 0.7249 | 0.3180 | 2.2552 (2.0220–2.6960) | 20 | 0.7517 | 0.3169 | 2.3727 (2.0321–2.7184) |
| 2013 | 22 | 0.7226 | 0.3124 | 2.2784 (2.0891–2.6781) | 18 | 0.7965 | 0.3182 | 2.4649 (2.1727–2.8691) |
| 2014 | 23 | 0.7346 | 0.3112 | 2.2674 (2.0637–2.7269) | 20 | 0.7475 | 0.3124 | 2.2937 (1.9450–2.6968) |
| 2015 | 25 | 0.7256 | 0.2887 | 2.3048 (2.0980–2.9050) | 21 | 0.7305 | 0.3137 | 2.3462 (2.1345–2.9075) |
| 2016 | 26 | 0.7263 | 0.2917 | 2.2865 (2.1137–2.8411) | 22 | 0.7638 | 0.3088 | 2.4013 (2.0575–2.8692) |
| 2017 | 26 | 0.7126 | 0.2794 | 2.3613 (2.1863–2.8238) | 18 | 0.7812 | 0.3215 | 2.3383 (2.1247–2.6098) |
| 2018 | 26 | 0.7140 | 0.2829 | 2.3805 (2.1130–2.8910) | 18 | 0.7603 | 0.3035 | 2.3724 (2.1472–2.5912) |
| 2019 | 26 | 0.6978 | 0.2851 | 2.3594 (2.1212–2.8257) | 21 | 0.7419 | 0.3048 | 2.4229 (2.1711–3.0387) |
| 2020 (break year, separate) | 28 | 0.7248 | — | 2.4886 | 19 | 0.7778 | — | 2.3306 |
| 2021 | 28 | 0.7192 | 0.2719 | 2.6185 (2.2001–2.9949) | 20 | 0.7635 | 0.2924 | 2.6058 (2.2715–2.9852) |
| 2022 | 28 | 0.7128 | 0.2730 | 2.6412 (2.2013–3.0030) | 19 | 0.7823 | 0.2920 | 2.5563 (2.2858–2.7888) |
| 2023 | 28 | 0.7000 | 0.2613 | 2.5603 (2.2677–2.9645) | 19 | 0.7879 | 0.3025 | 2.6172 (2.3527–2.7292) |
| 2024 | 29 | 0.7035 | 0.2787 | 2.4495 (2.2616–3.0053) | 18 | 0.7740 | 0.2611 | 2.7367 (2.3840–3.3314) |

Main sample: coverage ≥0.95, excluding 2011 and 2020; FAT additionally requires at least 20 fatal accidents. The 2011 and 2020 rows apply coverage ≥0.95 and the FAT minimum of 20 to those single years, and their employment shares are not shown. Among 19 countries with qualifying D_GE4 data in both 2008 and 2024, the country-specific median accident share fell from 0.7766 to 0.7164 (median change −0.0652; 17 decreased), the median employment share fell from 0.3556 to 0.2797 (change −0.0727), and the median ratio rose from 2.0946 to 2.3848 (change +0.3288; 17 increased). Among 12 countries with qualifying FAT data in both years, the median accident share was 0.7847 in 2008 and 0.7941 in 2024 (change −0.0067; 5 increased, 7 decreased), the median employment share fell from 0.3687 to 0.2927 (change −0.0655), and the median ratio rose from 2.1719 to 2.5783 (change +0.4467; 11 increased, 1 decreased).

### Table 4. Within-country-year difference between FAT and D_GE4 ISCO7-9 accident shares (main sample, both severities, FAT ≥20 fatal accidents)

| Year | Paired country-years, n | Median difference (FAT − D_GE4) | FAT share higher, n | FAT share lower, n |
|---|---|---|---|---|
| 2008 | 16 | +0.0258 | 12 | 4 |
| 2009 | 17 | +0.0131 | 9 | 8 |
| 2010 | 18 | +0.0556 | 13 | 5 |
| 2012 | 19 | +0.0495 | 13 | 6 |
| 2013 | 17 | +0.0539 | 13 | 4 |
| 2014 | 18 | +0.0151 | 11 | 7 |
| 2015 | 19 | +0.0332 | 13 | 6 |
| 2016 | 21 | +0.0458 | 14 | 7 |
| 2017 | 16 | +0.0622 | 12 | 4 |
| 2018 | 18 | +0.0701 | 13 | 5 |
| 2019 | 19 | +0.0527 | 14 | 5 |
| 2021 | 19 | +0.0638 | 13 | 6 |
| 2022 | 19 | +0.0653 | 16 | 3 |
| 2023 | 19 | +0.0541 | 15 | 4 |
| 2024 | 18 | +0.0801 | 14 | 4 |

Pairs require both D_GE4 (coverage ≥0.95) and FAT (coverage ≥0.95 and at least 20 fatal accidents) to qualify in the same country-year, excluding 2011 and 2020. Across all 273 paired country-years, the median difference was +0.0458 (195 higher, 78 lower). The 2024 median difference had a bootstrap 95% CI of 0.0175–0.1092. For the accident-to-employment share ratio, the 2024 paired FAT minus D_GE4 difference was +0.2739 (IQR +0.0307 to +0.3993; 14 of 18 higher) and the all-year paired median difference was +0.1386 (IQR −0.0265 to +0.3261; 195 of 273 higher). Across all 30 valid country-years in 2024 without the minimum fatal count rule, the median share difference was +0.0801 (23 higher).

### Table 5. Employment-share benchmark and accident-to-employment share ratio (Eurostat ESAW hsw_mi05 and LFS lfsa_egais)

**Panel A. 2024 main samples**

| Severity | Countries, n | Accident share median (IQR) | Employment share median (IQR) | Ratio median (IQR) | Bootstrap 95% CI | Ratio range | Ratio >1, n/n |
|---|---|---|---|---|---|---|---|
| D_GE4 | 29 | 0.7035 (0.6646–0.7440) | 0.2787 (0.2182–0.3190) | 2.4495 (2.2616–3.0053) | 2.2830–2.8218 | 1.7783 (RO) to 5.7282 (LU) | 29/29 |
| FAT (≥20 fatal accidents) | 18 | 0.7740 (0.7000–0.8026) | 0.2611 (0.2349–0.3056) | 2.7367 (2.3840–3.3314) | 2.4069–3.3314 | 1.5623 (AT) to 4.4251 (SE) | 18/18 |

**Panel B. Pooled main sample, 2008–2024**

| Severity | Country-years, n | Countries, n | Accident share median | Employment share median | Ratio median (IQR) | Bootstrap 95% CI | Ratio range | Ratio >1, n/n | Country-equal median |
|---|---|---|---|---|---|---|---|---|---|
| D_GE4 | 374 | 31 | 0.7232 | 0.2975 | 2.3619 (2.1272–2.8754) | 2.2044–2.7135 | 1.7469 (BG) to 5.7282 (LU) | 374/374 | 2.4742 |
| FAT (≥20 fatal accidents) | 290 | 27 | 0.7625 | 0.3091 | 2.4133 (2.1345–2.8691) | 2.2495–2.7068 | 1.0807 (IE) to 4.4251 (SE) | 290/290 | 2.4321 |

**Panel C. Complement ISCO1-5, 2024 main samples**

| Severity | Countries, n | Accident share median | Employment share median | Ratio median (IQR) | Ratio range | Ratio <1, n/n |
|---|---|---|---|---|---|---|
| D_GE4 | 29 | 0.2667 | 0.6939 | 0.3719 (0.3328–0.4596) | 0.2233–0.5830 | 29/29 |
| FAT (≥20 fatal accidents) | 18 | 0.1533 | 0.6805 | 0.2379 (0.1708–0.2695) | 0.0000–0.5766 | 18/18 |

**Panel D. Paired change from 2008 to 2024**

| Severity | Paired countries, n | Ratio median 2008 | Ratio median 2024 | Ratio change median (IQR) | Bootstrap 95% CI | Ratio increased, n/n | Accident share change median | Employment share change median |
|---|---|---|---|---|---|---|---|---|
| D_GE4 | 19 | 2.0946 | 2.3848 | +0.3288 (0.1235–0.4103) | 0.1498–0.4103 | 17/19 | −0.0652 | −0.0727 |
| FAT (≥20 fatal accidents) | 12 | 2.1719 | 2.5783 | +0.4467 (0.1251–0.5684) | 0.1477–0.5797 | 11/12 | −0.0067 | −0.0655 |

Ratio = ISCO7-9 accident share divided by ISCO7-9 LFS employment share in the same country-year, with the nine occupational categories as the denominator in both sources. LFS employment is self-reported, covers all industries and ages 15–74, whereas `hsw_mi05` covers NACE A and C–N; the ratio is a composition benchmark and not a per-worker injury rate. Bootstrap 95% CIs are from a country-cluster bootstrap (B = 2,000; seed 20261223).

### Table 6. Sensitivity analyses

**Panel A. FAT minimum count threshold, 2024 (coverage ≥0.95)**

| Minimum fatal accidents | Countries, n | ISCO7-9 median | Q1–Q3 |
|---|---|---|---|
| 0 | 25 | 0.7857 | 0.7219–0.8070 |
| 5 | 22 | 0.7876 | 0.7219–0.8026 |
| 10 | 21 | 0.7857 | 0.7219–0.8070 |
| 20 | 18 | 0.7740 | 0.7000–0.8026 |
| 50 | 10 | 0.8048 | 0.7219–0.8267 |
| 100 | 6 | 0.7942 | 0.7219–0.8070 |

**Panel B. Coverage threshold, 2024 (accident shares)**

| Coverage threshold | D_GE4 countries, n | D_GE4 median | FAT ≥20 countries, n | FAT ≥20 median |
|---|---|---|---|---|
| 0.80 | 29 | 0.7035 | 20 | 0.7740 |
| 0.90 | 29 | 0.7035 | 19 | 0.7814 |
| 0.95 | 29 | 0.7035 | 18 | 0.7740 |
| 0.98 | 26 | 0.7075 | 16 | 0.7740 |
| 0.99 | 23 | 0.7115 | 16 | 0.7740 |

**Panel C. Break years and break-in-series flags, pooled accident share**

| Sample | Country-years, n | ISCO7-9 median | Q1–Q3 | Bootstrap 95% CI |
|---|---|---|---|---|
| D_GE4, excluding 2011 and 2020 | 374 | 0.7232 | 0.6763–0.7563 | 0.7001–0.7391 |
| D_GE4, including 2011 and 2020 | 425 | 0.7249 | 0.6785–0.7567 | — |
| D_GE4, excluding all break-flagged country-years | 367 | 0.7246 | 0.6763–0.7566 | — |
| FAT ≥20, excluding 2011 and 2020 | 290 | 0.7625 | 0.6923–0.8241 | 0.7193–0.7941 |
| FAT ≥20, including 2011 and 2020 | 328 | 0.7651 | 0.6923–0.8241 | — |
| FAT ≥20, excluding all break-flagged country-years | 284 | 0.7619 | 0.6917–0.8228 | — |

**Panel D. Employment denominator and sample restrictions, accident-to-employment share ratio (pooled main sample unless stated)**

| Scenario | D_GE4 country-years, n | D_GE4 ratio median | FAT ≥20 country-years, n | FAT ≥20 ratio median |
|---|---|---|---|---|
| Main (nine-category denominator) | 374 | 2.3619 | 290 | 2.4133 |
| Total LFS employment as denominator | 374 | 2.3797 | 290 | 2.4341 |
| Excluding all break-flagged country-years | 365 | 2.3474 | 283 | 2.4069 |
| Including 2011 and 2020 | 425 | 2.3604 | 328 | 2.4133 |
| 2024 coverage ≥0.90 | 29 | 2.4495 | 19 | 2.7537 |
| 2024 coverage ≥0.95 | 29 | 2.4495 | 18 | 2.7367 |
| 2024 coverage ≥0.98 | 26 | 2.4264 | 16 | 2.6656 |

In 2024, the PC-based ISCO7-9 share (denominator total accidents including unknown occupation) matched the count-based share (nine-category denominator) across 30 countries (median absolute difference 0.0000, maximum 0.0001, Spearman correlation 1.0000); the two denominators are not interchangeable, and PC was used only as a consistency check. The maximum absolute country-year difference between ratios based on total LFS employment and the nine-category denominator was 0.2161. The Spearman correlation between the coverage ratio and the ISCO7-9 share across 502 valid D_GE4 country-years was 0.2283.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi05 country-years for 31 countries, 2008–2024 (527 potential country-years), 515 country-years with a D_GE4 total and 512 with a FAT total, 502 valid D_GE4 and 495 valid FAT country-years, coverage ≥0.95 selection, exclusion of 2011 and 2020, and the main samples in 2024 (29 countries for D_GE4; 18 countries for FAT with at least 20 fatal accidents).

![Figure 1](figures/Figure1.png)

- **Figure 2.** Annual median ISCO7-9 occupational group share with interquartile range and number of countries, 2008–2024, for D_GE4 and FAT in the main sample; 2011 and 2020 are shown separately.

![Figure 2](figures/Figure2.png)

- **Figure 3.** Country-specific ISCO7-9 share in 2024, for D_GE4 (all 30 valid countries) and FAT (main sample, 18 countries), ordered by the country-specific share.

![Figure 3](figures/Figure3.png)

- **Figure 4.** Within-country-year difference between FAT and D_GE4 ISCO7-9 shares, main sample, by year, and the nine occupational category median shares in 2024 for D_GE4 and FAT.

![Figure 4](figures/Figure4.png)

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by ISCO (NACE Rev. 2 activity A, C-N) (hsw_mi05) [online database]. DOI 10.2908/HSW_MI05. https://ec.europa.eu/eurostat/databrowser/ (accessed December 23, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Eurostat. Self-reported accidents at work – key statistics. Statistics Explained (Labour Force Survey ad hoc module 2020), data extracted in September 2021. https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/60465.pdf (accessed December 23, 2026).
5. Rommel A, Varnaccia G, Lahmann NA, Kottner J, Kroll LE (2016) Occupational injuries in Germany: population-wide national survey data emphasize the importance of work-related factors. PLoS ONE **11**, e0148798. DOI: 10.1371/journal.pone.0148798.
6. Chau N, Bhattacherjee A, Kunar BM, Lorhandicap Group (2009) Relationship between job, lifestyle, age and occupational injuries. Occup Med **59**, 114–119. DOI: 10.1093/occmed/kqp002.
7. Merisalu E, Leppälä J, Jakob M, Rautiainen RH (2019) Variation in Eurostat and national statistics of accidents in agriculture. Agronomy Research. DOI: 10.15159/ar.19.190.
8. Eurostat. Employed persons by sex, age, employment status and occupation (lfsa_egais) [online database]. https://ec.europa.eu/eurostat/databrowser/view/lfsa_egais/ (accessed December 23, 2026).
9. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
10. Lim SS, Yoon JH, Rhie J, Bae SW, Kim J, Won JU (2018) The relationship between free press and under-reporting of non-fatal occupational injuries with data from representative national indicators, 2015: focusing on the lethality rate of occupational injuries among 39 countries. Int J Environ Res Public Health **15**, 2856. DOI: 10.3390/ijerph15122856.
11. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, Davis LK, Hemmingsson T, Jönsson J, Håkansta C, Orellana C (2021) Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med **79**, 3–9. DOI: 10.1136/oemed-2021-107856.
12. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
13. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
14. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
15. Ichihara G, Matsukawa T, Kitamura F, Yokoyama K (2019) Risk factors for occupational accidents in agricultural enterprises in Japan. Ind Health **57**, 627–636. DOI: 10.2486/indhealth.2017-0218.
16. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. DOI: 10.2486/indhealth.2026-0087.
17. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748. DOI: 10.3390/ijerph16234748.
18. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
