# Realizing continuous recycling of wasted LCO based on extractants functioning as H+ diffusion pump

本地 PDF · [原件](inbox.pdf) · [DOI 10.1016/j.cej.2025.161792](https://doi.org/10.1016/j.cej.2025.161792) · [返回目录](../目录.md)

<!-- Page 1 -->

Chemical Engineering Journal 510 (2025) 161792

Contents lists available at ScienceDirect

# Chemical Engineering Journal

journal homepage: www.elsevier.com/locate/cej

## Realizing continuous recycling of wasted LCO based on extractants functioning as H<sup>+</sup> diffusion pump

Liang Lou , Junkai Xiong , Xinghua Guan , Liankang Ye , Houqiang Shi , Qihui Guo , Lvye Yang , Xiang Ge<sup>*</sup>

_Department of Materials and Metallurgy, Guizhou University, Guiyang, Guizhou 550025, China_

|A R T I C L E I N F O|A B S T R A C T|
|---|---|
|_Keywords:_<br>Lithium-ion batteries recycle<br>Continuous production<br>Extractant<br>H<sup>+ </sup>diffusion pump<br>Le Chatelier principle|The recycling of spent lithium-ion batteries (LIBs) has significant importance, yet the efficiency in conventional<br>hydro-extraction metallurgy is limited by the batch-to-batch production with the additional use of strong acid<br>and alkali. Herein, we report the successful realization of continuous recycling of wasted lithium cobalt oxide<br>(LCO) with high efficiency in an innovative leaching solution||extractant||stripping solution system, featuring<br>the use of extractant as the H<sup>+ </sup>ion diffusion pump. This system integrates ascorbic acid (VC) as the leaching<br>agent, Di-(2-ethylhexyl) phosphoric acid (P204) as the extractant, and oxalic acid (OA) as the stripping and<br>precipitation agent, working synergistically to achieve cobalt leaching, transfer, and precipitation. Unlike con-<br>ventional protocols, the leaching region could self-regulate its pH value because the H<sup>+ </sup>consumed/generated is<br>simultaneously compensated, thus enabling high efficiency (complete leaching was achieved in 7 min at 80<sup>◦</sup>C,<br>with 85 % extraction efficiency reached in 10 min) due to the Le Chatelier principle and avoiding the need for<br>additional acid or alkali, thus enabling continuous production. Additionally, the extractant remains stable and<br>perfectly isolates the leaching and stripping phases or agents to prevent non-selective compounds migration,<br>enabling long-term recovery operations. Our strategy, which utilizes the extractant as an H<sup>+ </sup>diffusion pump, is<br>expected to be generally applicable for realizing continuous and efficient production in various hydrometal-<br>lurgical processes.|

## **1. Introduction**

Continuous production refers to a process in which raw materials are continuously fed, and products are continuously discharged throughout the operation [1]. Compared to batch production, it offers greater scalability, stability, and economic efficiency [2,3]. Additionally, its higher level of automation reduces human intervention, lowers energy consumption, and decreases operational costs, making it widely adopted in chemical engineering [4,5].

The recycling of spent LIBs holds significant importance in terms of environmental protection, economic benefits, and resource utilization [6–9]. The conventional hydrometallurgical approach for recycling spent LIBs predominantly relies on the dissolution of transition metal elements and lithium using strong acids (e.g. H2SO4) and reducing agents (e.g. H2O2), followed by the separation of these elements through solvent extraction or chemical precipitation. These methods are limited by relatively high energy consumption, significant usage of corrosive

chemicals and intermittent operation. Achieving continuous leaching and separation is highly expected to improve economic and environmental efficiency. However, few studies have successfully realized the continuous processing during the hydrometallurgical recycling of spent LIBs materials [10–13]. Fundamentally, the extraction of target elements from the used raw materials (which contain various types of elements) is typically carried out by leaching followed by selective precipitation, during which the required elements can be selectively dissolved and therefore separated from other insoluble impurities [14–17]. These two stages (leaching and precipitation) are inherently contradictory: leaching requires the dissolution of the target elements from the used materials into the solution, while precipitation demands the target elements to be insoluble, which limits traditional hydrometallurgical methods on batch operations [18,19]. To achieve continuous hydrometallurgy by simultaneously dissolving and precipitating the target elements without removing insoluble impurities, the most straightforward approach is to isolate the dissolution and precipitation

* Corresponding author.

_E-mail address:_ xge@gzu.edu.cn (X. Ge).

https://doi.org/10.1016/j.cej.2025.161792 Received 26 December 2024; Received in revised form 17 March 2025; Accepted 19 March 2025 Available online 21 March 2025

1385-8947/© 2025 Elsevier B.V. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

<!-- Page 2 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

systems and facilitate the directional transfer of the target elements between these two systems using a suitable medium.

Solvent extraction is commonly used for the separation, enrichment and purification of target elements [20–22]. It relies on the different solubility of the target elements in the two-phase (extractant phase vs. aqueous solution phase) system to realize the recovery of target elements [23,24]. Fundamentally, the extractant can be considered as a bridge between the leaching and stripping solution, within which the target elements can be transferred selectively. However, conventional acidic extractants (e.g. p204, p507, c272, etc.) usually require saponification to consume the H<sup>+</sup> ions to improve the extraction capacity for the target elements [25,26]. The saponification step uses strong alkali to neutralize the extractant, which irreversibly increase the pH to the value which is higher than that required for leaching, thus disabling continuous production [27,28]. After extracting the target elements from the leaching solution to the extractant, acids are added to the extractant containing target elements for stripping [29]. Theoretically, the net consumption of H<sup>+</sup> ions is zero throughout the process (the above leaching, striping and extraction steps). It’s possible to realize continuous recycling if the generation and consumption of H<sup>+</sup> ions are not regulated by the extra addition of alkali and acidic reagents. Unfortunately, to our knowledge, this has not been reported potentially because it’s challenge to conceive and establish reaction systems where the pH value can be self-regulated to maximize the reaction efficiency in each region.

Herein, we present a continuous recycling protocol for wasted LCO with high efficiency by using aqueous solution of VC as leaching solution, P204 as extractant and OA as the stripping & precipitating agent, forming a leaching solution (VC)||extractant (P204)||stripping solution (OA) configuration. At the leaching solution side, when the dissolved Co<sup>2+</sup> ions are transferred from the leaching solution to the extractant, the H<sup>+</sup> ions consumed for leaching LCO in the leaching solution are simultaneously compensated by absorbing the H<sup>+</sup> ions at the leaching solution-extractant interface [30–33]. Meanwhile, at the stripping solution side, when the Co<sup>2+</sup> ions are precipitated with the OA, the released H<sup>+</sup> ions are simultaneously compensated by being absorbed at the leaching solution||extractant interface [34,35]. The depletion of H<sup>+</sup> ions at the leaching solution-extractant interface and the enrichment of H<sup>+</sup> ions at the extractant-stripping solution interface creates a concentration gradient, thus enabling the extractant to simultaneously function as a H<sup>+</sup> diffusion pump. As a result, the overall reaction with net zero consumption of H<sup>+</sup> ions is proceeded without adding extra alkali and acid (which is necessary in conventional extracting process during saponification and stripping, respectively). The above mechanism enables the successful realization of the continuous recycling protocol. Furthermore, the self-regulated pH value endows the leaching, stripping and precipitation regions to all function at desired pH value respectively to achieve high efficiency for each step (under optimal conditions, over 98 % of cobalt is recovered). Our strategy by using extractant as a H<sup>+</sup> diffusion pump is expected to provide general guidance for achieving continuous hydrometallurgical protocols with high efficiency.

## **2. Experimental section**

### _2.1. Preparation of leachate, extractant and the stripping solvent_

The leachate was prepared by dissolving ascorbic acid (Vitamin C, VC) in DI-water (0.3 M). The extractant was prepared by mixing Di-(2ethylhexyl) phosphoric acid (P204) and sulfonated kerosene (SK) with the volume ratio of P204 being 30 %. The stripping solvent was prepared by dissolving oxalic acid (OA) in DI-water (0.2 M).

### _2.2. Leaching and extraction of cobalt_

For characterization, batch protocol was first used to study the reaction kinetics. A total of 100 mg of cathode material (LCO; 99 %;

Guangdong Canrd New Energy Technology Co., Ltd.) and 10 mL leachate were added to a glass vial. The glass vial was then heated in an oil bath. ICP-OES (Inductively Coupled Plasma Optical Emission Spectrometer) was used to measure the concentration of dissolved Co<sup>2+</sup> ions during the leaching process to study the kinetics of the leaching process.

After leaching, the extractant was added to the glass vial with O/A = 0.5. The UV–Vis (Ultraviolet–Visible Spectrometry, Shimadzu UV-2700) was used to measure the concentration of extracted Co<sup>2+</sup> ions to study the extraction efficiency of extractant.

After the extraction process, the extractant was transferred into stripping solvent with O/A = 0.5 under stirring for precipitating Co<sup>2+</sup> ions. The Li<sup>+</sup> ions could be accumulated during 5 recycling cycles and finally convert into lithium carbonate (Li2CO3) by adjusting the pH to 14.0 with a saturated sodium carbonate (Na2CO3) solution at 90 ℃.

All experiments were carried out at least three times to ensure the accuracy of the results. And the stirring speed for both leaching and stripping processes is 500 r/min.

### _2.3. Cathode regeneration and electrochemical tests_

To regenerate the cathode materials, the precipitates obtained from stripping process was calcinated at 300<sup>◦</sup> C for 5 h. Subsequently, Lithium hydroxide (LiOH, 98 %; Shanghai Saen Chemical Technology Co., Ltd.) with a molar quantity 5 % higher than corresponding amount of the cobalt elements was added and thoroughly ground. The mixture was further calcined at 850<sup>◦</sup> C for 10 _h_ to regenerate the cathode material (RLCO). The XRD (X-Ray Diffraction, Rigaku Ultma IV) and XPS (X-Ray Photoelectron Spectroscopy, Thermo Scientific K-Alpha) were used to study the phase and bonding structure of the compounds mentioned above, respectively.

The working electrodes were prepared by slurry coating process. The slurry contained 80 wt% cathode materials, 10 wt% acetylene black (AB) and 10 wt% poly vinylidene fluoride (PVDF) dissolved in N-methyl pyrrolidinone (NMP) with the solid–liquid ratio of 0.3 g / 10 mL. The slurry was coated on aluminum foil, and then vacuum-dried at 110<sup>◦</sup> C for 12 h. The dried electrodes were then punched using a 12.7 mm φ disc punch (Ted PELLA, INC) and weighted with a microbalance with the readability of 0.001 mg (MSA6.6S-000-DM, Sartorius). The punched electrodes were then assembled in an argon-filled glove box (Mikrouna Universal). The coin-type cells (CR2032, Panasonic) used lithium sheets as counter electrodes, microporous polypropylene film (Celgard 2400) as the separators, and 1.0 M LiPF6 dissolved in EC: DMC (3:7) as the electrolyte were assembled for electrochemical tests. All electrochemical tests were carried out at 25<sup>◦</sup> C. The cycle test and rate capability were performed on LANHE CT3001A battery tester. The CV and EIS were tested on CHI660E electrochemical workstation.

### _2.4. Achieving continuous extraction and stripping_

To enable continuous hydrometallurgical recycling of cobalt from the discarded LCO, the extractant functions as a bridge to integrate the leaching and precipitation processes. While leaching and precipitation remain distinct stages, the extractant continuously transfers Co<sup>2+</sup> ions from the leachate and subsequently strips them into the stripping solvent, thereby enabling a continuous process. To demonstrate its practical applicability, a peristaltic pump was employed to enhance the transport efficiency of Co<sup>2+</sup> ions throughout the system.

## **3. Results and discussions**

Unlike conventional batch-to-batch extractant recycling protocols where the leaching, extracting, striping and precipitation steps are each performed in individual systems (where each region requires different pH value, thus necessitating the addition of extra alkali or acids which disables the realization of continuous processing,as shown in Fig. S1), our continuous recycling protocol is featured by using the extractant to

2

<!-- Page 3 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

contact the leaching solution and the precipitation solution simultaneously [36]. We demonstrate the leaching solution||extractant||stripping solution system as an example. As shown in Fig. 1a and 1b, the generation of Co<sup>2+</sup> ions and the simultaneous consumption of H<sup>+</sup> ions in the leaching solution drives the transfer of the corresponding ions from/ to the leaching solution-extractant interface. At the stripping side, the precipitation of Co<sup>2+</sup> and the simultaneous release of H<sup>+</sup> in the stripping solution drives the transfer of the corresponding ions from/to the extractant-stripping solution interface. The above processes lead to the concentration gradients of H<sup>+</sup> ions, enabling the continuous diffusion of the corresponding ions. The simultaneous leaching, transfer, and precipitation of Co<sup>2+</sup> ions enable the reaction protocol to be continuous. The key to realize efficient and continuous recycling is the diffusion of H<sup>+</sup> ions endow each region to self-regulate and buffer the pH value. As summarized in Fig. 1c, the fundamental essence for realizing continuous recycling relies on the proper treatment of generated/consumed H<sup>+</sup> ions, which conventionally requires steps like saponification (extra addition of alkali or acids). By establishing a reaction system where the extractant acts as a H<sup>+</sup> diffusion pump, the leaching solution remains weakly acidic while the consumed H<sup>+</sup> is simultaneously compensated by those released during the extraction process. Compared to conventional extraction methods, our approach ensures the property of each region to be consistent over time, thereby enabling a seamless and continuous hydrometallurgical process.

Our continuous recycling strategy is expected to improve the leaching efficiency as the compensation of consumed H<sup>+</sup> is beneficial due to Le Chatelier principle [37]. The leaching performance for various types of cathode materials is summarized in Fig. 2a and 2b, while

photographs of the leaching solution after complete leaching of LCO at different solid-to-liquid ratios are presented in Fig. S2. VC has demonstrated excellent performance as a standalone leaching agent for LCO, LMO (lithium manganese oxide), and low-nickel NCM cathode materials (for LCO, complete leaching was achieved within 15 min at 50<sup>◦</sup> C) [38–41]. Noteworthy, the weak acidity of VC ensures selective leaching, effectively preventing the introduction of impure ions. As shown in Figs. 2c and S3, for aluminum foil (common impurity for practical recycling) with a thickness of 35 μm, only 25 % of the aluminum reacted at 80<sup>◦</sup> C even after 50 h in highly concentrated (0.6 M) VC solution. The leaching kinetics can be well-described by the shrinking-core model (details in the Supporting Information) [14,42]. For the leaching kinetics of LCO in VC (Fig. 2d-f), the calculated activation energy (Ea) of 41.07 kJ/mol suggests that leaching can be conducted efficiently at low temperatures with a fast-leaching rate. Interestingly, when the VC solution is used independently for leaching (the case in conventional batch-to-batch protocols), only 1/4 of the consumed VC is used as a reducing agent, while the others merely provide H<sup>+</sup> ions during the leaching process. This mismatch limits the full utilization of its reducing potential. (as described in Eq. S7). Nevertheless, in the leaching solution||extractant||stripping solution system developed in this work, VC<sup>2−</sup> (C6H6O62-) plays a crucial role in maintaining the leaching solution in a weakly acidic environment, aligning with the optimal extraction conditions. Furthermore, the simultaneous compensation of H<sup>+</sup> ions from the leaching solution||extractant interface to the leaching solution enables VC<sup>2−</sup> to recombine with H<sup>+</sup> ions, regenerating VC and thereby improving its overall utilization.

After leaching, precipitation is needed for collecting the extracted

**Fig. 1.** Schematic illustration explaining how continuous recycling can be realized by using extractant acting as H<sup>+</sup> diffusion pump. (a) Schematic illustration showing the key for continuous element recovery using extractant-based hydrometallurgy is the exchange of protons between leaching and striping system could enable the continuous transfer of targeted element. (b) In the case of using P204 type extractant, the relative priority during bonding formation for proton or metallic cation is determined by pH value. (c) Compared to conventional extractant hydrometallurgy, our system based on using the extractant acting as the H<sup>+</sup> diffusion pump enables the in-situ and continuous transfer of Co<sup>2+</sup> from leachate to extractant and the further transfer to precipitant, which is essential to realize continuous recycling.

3

<!-- Page 4 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

**Fig. 2.** Leaching kinetics of LCO in aqueous ascorbic acid (VC) leachate. (a) The time required for complete leaching of different cathode materials in the VC leachate at 80<sup>◦</sup> C with a solid–liquid ratio of 5. (b) The time required for complete leachate of LCO in VC with different concentrations at 50<sup>◦</sup> C with a solid–liquid ratio of 5. (c) Limited corrosion of the aluminum foil in VC solution. (d-f) Leaching kinetics of LCO in VC aqueous solution.

metallic ions. The property of the extractant (the ability for extractant to efficiently extract and strip ions) is essential for achieving continuous production in our leaching solution||extractant||stripping solution system. UV–visible spectroscopy was used to determine the concentration

of Co<sup>2+</sup> in the extractant after leaching (Fig. S4). For conventional extraction strategy (leachate-extractant solution system), the extraction capacity typically corresponds to the saponification rate (usually below 60 % to avoid emulsification). Remarkably, for our leaching solution||

**Fig. 3.** Extraction and stripping characteristics of P204: (a) The extraction efficiency at different temperatures. (b) The extraction efficiency at different VC concentrations. (c) The extraction efficiency at different reaction times. (d) The key for realizing continuous extraction relies on the extractant functioning as H<sup>+</sup> pump, which is different from conventional recycling method where the pH value would change as the reaction proceeds. (e) The striping efficiency at different concentrations of oxalic acid (OA). (f) XRD pattern of the precipitate.

4

<!-- Page 5 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

extractant||stripping solution system, the extract capacity is significantly enhanced to 93.3 % (corresponding to a Co<sup>2+</sup> concentration of 0.424 M in a 30 % P204 extractant shown in Fig. S5). The photographs of the leaching solution||extractant system after complete extraction are presented in Fig. S6. Even at an extraction capacity of 80 % (the concentration of Co<sup>2+</sup> being 0.4 M, as shown in Fig. S7), the extractant exhibits low viscosity, maintaining excellent fluidity and effective organic-to-aqueous (O/A) phase stratification. The effects of temperature, VC concentration, and extraction time on extraction efficiency were systematically examined (as shown in Fig. 3a-c). Under appropriate stirring, the extractant could extract approximately 75 % Co<sup>2+</sup> from the leaching solution in 10 min. Such an efficient extraction is primarily attributed to the stable pH value of the extractant (thus high activity) due to the self-regulated pH value (Figs. 3d and S8; further details are discussed in the SI). For Co<sup>2+</sup> stripping, OA was employed to replace traditional sulfuric acid (H2SO4), which can ensure a high

stripping efficiency (as shown in Mov. 1) while preventing the decomposition of the extractant in strong acidic environment [43,44]. Moreover, a lower concentration (0.1 M) of OA is sufficient to achieve effective Co<sup>2+</sup> stripping (Fig. 3e). The extractant||stripping solution system also shows general adaptability at different O/A ratios (Fig. S9) and different concentration of Co<sup>2+</sup> within the extractant (Fig. S10). The reaction at the extractant-stripping solution interface involves the exchange of H<sup>+</sup> ions (from OA in the stripping solution) and Co<sup>2+</sup> ions (from the extractant). The Co<sup>2+</sup> precipitates as cobalt oxalate dihydrate (CoC2O4⋅2H2O, as described in Eq. S8 and illustrated in Fig. 3f) in the stripping solution while simultaneously the H<sup>+</sup> ions are released and then diffuse back to the leaching solution-extractant interface, where they combine with VC<sup>2−</sup> , as previously discussed. Throughout this process, the continuous extraction of Co<sup>2+</sup> is successfully realized owing to the self-regulated pH value in each region, which is achieved by using the extractant as the H<sup>+</sup> diffusion pump. This is different from

**Fig. 4.** Regeneration of cathode material (R-LCO) and its performance characterization: (a) SEM images of the precursor. (b) SEM images of the regenerated R-LCO. (c) XRD patterns of the pristine cathode material (P-LCO) and R-LCO. (d-f) XPS spectra of P-LCO and R-LCO. (g) Electrochemical performance of R-LCO in comparison to P-LCO.

5

<!-- Page 6 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

conventional protocols where the extraction of Co<sup>2+</sup> results in the consumption/accumulation in each region (where extra addition of alkali/ acid is required). The realization of continuous recycling as well as the advantages including high reaction kinetics for leaching, striping and precipitation are expected to offer superior operational efficiency and economic feasibility.

To demonstrate our recycling strategy is compatible with closed-loop design, LCO was regenerated by using the precipitate as the raw material. The precipitate was calcined at 300<sup>◦</sup> C for 5 h to form particles (Co3O4) with an average size of 40 nm (Fig. 4a, the reaction is shown in Eq. S9). These particles were used as the precursor and mixed with an appropriate amount of LiOH (105 % of the stoichiometric molar ratio relative to cobalt) and ground evenly. The mixture was then heated at 850<sup>◦</sup> C for 10 h (the reaction is shown in Eq. S10) to produce regenerated LCO (R-LCO, Fig. 4a) [14,45,46]. The R-LCO was characterized alongside commercial pristine LCO (P-LCO) using XRD (Fig. 4c) and XPS (Fig. 4d-f). The XRD patterns and XPS spectra show peaks with identical positions and intensities, confirming that the crystal structure and elemental valence states of R-LCO matched those of P-LCO. This demonstrates the successful synthesis of LCO material with high purity. The high purity of the products obtained from continuous production can be directly used as raw materials for preparing the cathode. To evaluate the electrochemical performance, R-LCO and P-LCO were assembled into half-cells using lithium foil as the counter electrode. As shown in Fig. 4g, at a current density of 0.5C and within a voltage range of 3.0–4.5 V, the initial discharge capacity of R-LCO was 200.2 mAh/g, comparable to that of P-LCO (203.2 mAh/g) [47]. After 100 cycles, the R-LCO retained a discharge capacity of 151.0 mAh/g with a coulombic efficiency of 99.35 %. These results underscore the commercial potential of R-LCO, demonstrating its viability as a cost-effective and high-performance

material for battery applications.

To achieve long-term continuous recycling, maintaining the stability of the extractant and ensuring its barrier effect (isolating the leaching and stripping solution) are crucial. The extractant enables seamless integration of leaching, extraction, and stripping processes, ensuring the continuous recovery of cobalt elements with high efficiency and purity. To quantify the long-term stability of the extractant, we performed a batch-to-batch experiment to study the extraction efficiency of the extractant across multiple cycles of extraction and stripping. Even after 11 cycles, the extraction efficiency was maintained at 95 % (Fig. 5a). This demonstrates the extractant’s ability to consistently maintain its extraction capacity within the designed leaching solution||extractant|| stripping solution system, thereby ensuring the feasibility of continuous production.<sup>13</sup> C NMR and FT-IR spectra were used to characterize the stability of extractant after different cycles of extraction and stripping (Figs. 5b, 5c, S11 and S12) [48,49]. The<sup>13</sup> C NMR spectra showed no significant changes in peak positions, confirming that the structural integrity of P204 and SK were preserved. Similarly, the FT-IR spectra showed no noticeable changes, indicating that the extractant remained chemically stable. Even after multiple cycles,<sup>13</sup> C NMR spectra of the extractant (Fig. 5b) did not exhibit characteristic peaks of OA or VC (δ _>_ 100 ppm, as shown in Fig. S11). Additionally, FT-IR spectroscopy showed no υO-H (3700–3200 cm<sup>−1</sup> ) from H2O, OA (Fig. S13) or VC (Fig. S14) in the extractant (Fig. 5c). This indicates the Co<sup>2+</sup> and H<sup>+</sup> exchanges stably during recycling without introducing other undesirable impurity (for example, the stripping agent of OA does not diffuse into the extractant and might further diffuse into the leaching solution) is crucial for avoiding unwanted intercross for the leaching solution and stripping solution. These findings suggest that the solubility of H2O, VC, and OA in the extractant is very low, indicating that the extractant can

**Fig. 5.** The reusability of extractant endows the continuous recycling protocol with economic competitiveness. (a) Extraction efficiency of the extractant remains stable across various recycling cycles. (b and c) Characterization of the extractant including<sup>13</sup> C NMR spectra and FT-IR spectra of across multiple recycling cycles, respectively. (d) Proof of concept demonstration showing the continuous recycling process with high efficiency. (e) Advantages of the proposed continuous hydrometallurgical approach.

6

<!-- Page 7 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

effectively isolate the leaching and stripping phases. As proof of concept, we demonstrate the viability for realizing continuous recycling and practical controllability by using the peristaltic pump as a connector for improving the efficiency (Fig. 5d). The in-situ leaching, extraction and stripping of the cobalt elements were achieved synchronously (see the demonstration in Mov.2). After 5 cycles of continuous production, lithium ions enriched in the leachate were converted into Li2CO3 by adding Na2CO3 to the leachate at 90<sup>◦</sup> C (Fig. S15), with a recovery efficiency of up to 85 %. Compared to the existing spent LIBs recycling strategies, our continuous recycling strategy realized in the leaching solution||extractant||stripping solution system has the characteristics of efficient recovery, environment friendliness, safety, low cost, and scalability (Fig. 5e, Table S1, environment impact, which is evaluated based on the chemical hazards and the pollution like wastewater and toxic gas emission; safety, which is evaluated based on the chemical hazard, reaction temperature, danger of manual operation and so on; economic benefit, which is evaluated based on the cost and revenue for the entire recovery process; scalability, which is derived from the potential application of these strategies in industry; and the recycling efficiency is evaluate based on the experimental data from our study and other relevant literature sources) [50–55], and demonstrates significant advantages in terms of economic benefits, energy consumption efficiency, and greenhouse gas (GHG) emission reduction (Tables S2-S6). Considering that using the extractant as the H<sup>+</sup> diffusion pump is not limited to recycling specific materials, our strategy is expected to provide a generally effective solution for intelligent and efficient hydrometallurgy in various fields.

## **4. Conclusion**

By using the acidic extractant to function as the H<sup>+</sup> diffusion pump, we have successfully achieved continuous recycling of wasted LCO by designing a leaching solution||extractant||stripping solution system. The self-regulated pH in each region endows the protocol to be highly efficient. The leaching of LCO completes within 7 min at 80<sup>◦</sup> C. The extraction capacity reaches up to 93.3 % under optimal conditions, far surpassing the capabilities of traditional saponification-based extraction methods. The high efficiency is enabled by Le Chatelier principle because the ions consumed in each region are simultaneously compensated. When working in the continuous system, the extractant is highly stable, capable of sustaining long-term continuous production, and effectively isolates the leaching and stripping agent/phases. Our strategy based on using the extractant as the H<sup>+</sup> diffusion pump is not limited to specific materials, thus being expected for realizing highly efficient continuous protocol for various chemical engineering protocols.

### **CRediT authorship contribution statement**

**Liang Lou:** Writing – original draft, Software, Methodology, Data curation. **Junkai Xiong:** Software, Project administration. **Xinghua Guan:** Software, Data curation. **Liankang Ye:** Resources, Methodology. **Houqiang Shi:** Resources, Methodology. **Qihui Guo:** Visualization, Software. **Lvye Yang:** Visualization, Supervision, Software. **Xiang Ge:** Writing – review & editing, Project administration, Investigation, Funding acquisition.

### **Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

### **Acknowledgements**

This work was supported by the National Natural Science Foundation of China (52262030) and Natural Science Foundation of Guizhou

Science and Technology Department (QKHJC-ZK[2024]-ZD024). Natural Science Research Project of Guizhou Provincial Department of Education ([2022]041).

### **Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi. org/10.1016/j.cej.2025.161792.

### **Data availability**

Data will be made available on request.

## **References**

- [1] S.L. Lee, T.F. O’Connor, X. Yang, C.N. Cruz, S. Chatterjee, R.D. Madurawe, C. M. Moore, L.X. Yu, J. Woodcock, Modernizing pharmaceutical manufacturing: from batch to continuous production, J. Pharm. Innov. 10 (2015) 191–199, https://doi.org/10.1007/s12247-015-9215-8.

- [2] P. Plouffe, A. Macchi, D.M. Roberge, From Batch to Continuous Chemical Synthesis—A Toolbox Approach, Organic Process Research & Development 18 (2014) 1286–1294, https://doi.org/10.1021/op5001918.

- [3] X. Han, M. Poliakoff, Continuous reactions in supercritical carbon dioxide: problems, solutions and possible ways forward, Chem. Soc. Rev. 41 (2012) 1428, https://doi.org/10.1039/c2cs15314a.

- [4] D. Shavel, M. Cadavid, A. Iba´nez, A. Carrete, Cabot, Continuous Production of ˜ Cu2ZnSnS4 Nanocrystals in a Flow Reactor, J. Am. Chem. Soc. 134 (2012) 1438–1441, https://doi.org/10.1021/ja209688a.

- [5] Y.-J. Jeon, S.-K. Kim, Continuous production of chitooligosaccharides using a dual reactor system, Process Biochem. 35 (2000) 623–632, https://doi.org/10.1016/ s0032-9592(99)00118-1.

- [6] W. Yu, Y. Guo, S. Xu, Y. Yang, Y. Zhao, J. Zhang, Comprehensive recycling of lithium-ion batteries: Fundamentals, pretreatment, and perspectives, Energy Storage Mater. 54 (2023) 172–220, https://doi.org/10.1016/j.ensm.2022.10.033.

- [7] X. Ge, S. Cao, Z. Lv, Z. Zhu, Y. Tang, H. Xia, H. Zhang, J. Wei, W. Zhang, Y. Zhang, Y. Zeng, X. Chen, Mechano-Graded Electrodes Mitigate the Mismatch between Mechanical Reliability and Energy Density for Foldable Lithium-Ion Batteries, Adv Mater 34 (2022) e2206797, https://doi.org/10.1002/adma.202206797.

- [8] X.H. Yan, T.B. Li, Y.G. Xiong, X. Ge, Synchronized ion and electron transfer in a blue T-NbO with solid-solution-like process for fast and high volumetric charge storage, Energy Storage Mater. 36 (2021) 213–221, https://doi.org/10.1016/j. ensm.2020.12.031.

- [9] Y. Xiong, D. Zhang, X. Ruan, S. Jiang, X. Zou, W. Yuan, X. Liu, Y. Zhang, Z. Nie, D. Wei, Artificial Intelligence in Rechargeable Battery, Advancements and Prospects, Energy Storage Mater. (2024) 103860, https://doi.org/10.1016/j. ensm.2024.103860.

- [10] B. Zhang, A.B. Weberg, A.J. Ahn, M. Guron, L.O. Jones, M.R. Gau, G.C. Schatz, E. J. Schelter, A sustainable cobalt separation with validation by techno-economic analysis and life-cycle assessment, Chem (2024), https://doi.org/10.1016/j. chempr.2024.10.028.

- [11] Z. Chen, Y. Zhou, Y. Li, T. Li, Selective lithium recovery and regeneration of ternary cathode from spent lithium-ion batteries: Mixed HCl-H2SO4 leaching-spray pyrolysis approach, J. Energy Chem. 98 (2024) 284–293, https://doi.org/10.1016/ j.jechem.2024.07.001.

- [12] X. Zhang, M. Zhu, Recycling spent lithium-ion battery cathode: an overview, Green Chem. 26 (2024) 7656–7717, https://doi.org/10.1039/d4gc01781a.

- [13] M.K. Tran, M.-T.-F. Rodrigues, K. Kato, G. Babu, P.M. Ajayan, Deep eutectic solvents for cathode recycling of Li-ion batteries, Nat. Energy 4 (2019) 339–345, https://doi.org/10.1038/s41560-019-0368-4.

- [14] T. Li, Y. Xiong, X. Yan, T. Hu, S. Jing, Z. Wang, X. Ge, Closed-loop cobalt recycling from spent lithium-ion batteries based on a deep eutectic solvent (DES) with easy solvent recovery, J. Energy Chem. 72 (2022) 532–538, https://doi.org/10.1016/j. jechem.2022.05.008.

- [15] Z. Wang, S. Li, T. Li, T. Hu, X. Ge, Deep eutectic solvents (DESs) for green recycling of wasted lithium-ion batteries (LIBs): progress on pushing the overall efficiency, Min. Metall. Explor. 39 (2022) 2149–2165, https://doi.org/10.1007/s42461-02200660-7.

- [16] F. Huang, T. Li, X. Yan, Y. Xiong, X. Zhang, S. Lu, N. An, W. Huang, Q. Guo, X. Ge, Ternary Deep Eutectic Solvent (DES) with a Regulated Rate-Determining Step for Efficient Recycling of Lithium Cobalt Oxide, ACS Omega 7 (2022) 11452–11459, https://doi.org/10.1021/acsomega.2c00742.

- [17] J. Wu, L. Xiao, L. Shen, J.-J. Ran, H. Zhong, Y.-R. Zhu, H. Chen, Recent advancements in hydrometallurgical recycling technologies of spent lithium-ion battery cathode materials, Rare Met. 43 (2024) 879–899, https://doi.org/10.1007/ s12598-023-02437-3.

- [18] L. Lou, X. Liu, Y. Wang, T. Hu, Z. Wang, H. Shi, J. Xiong, S. Jing, L. Ye, Q. Guo, X. Ge, Achieving reusability of leachate for multi-element recovery of the discarded LiNixCoyMn1-x-yO2 cathode by regulating the co-precipitation coefficient, Chin. Chem. Lett. (2024) 109726, https://doi.org/10.1016/j.cclet.2024.109726.

- [19] X. Lai, Y. Huang, H. Gu, C. Deng, X. Han, X. Feng, Y. Zheng, Turning waste into wealth: A systematic review on echelon utilization and material recycling of retired

7

<!-- Page 8 -->

_Chemical Engineering Journal 510 (2025) 161792_

_L. Lou et al._

lithium-ion batteries, Energy Storage Mater. 40 (2021) 96–123, https://doi.org/ 10.1016/j.ensm.2021.05.010.

- [20] Y. Hu, H. Su, Z. Zhu, T. Qi, Q. Pang, Environmentally benign techniques of lithium extraction from salt lakes: a review, Environ. Chem. Lett. 22 (2024) 105–120, https://doi.org/10.1007/s10311-023-01669-0.

- [21] J. Van Stee, G. Hermans, J.J. John, K. Binnemans, T. Van Gerven, Cobalt/nickel purification by solvent extraction with ionic liquids in millifluidic reactors: From single-channel to numbered-up configuration with solvent recycle, Chem. Eng. J. 479 (2024) 147234, https://doi.org/10.1016/j.cej.2023.147234.

- [22] T. Kanagasundaram, O. Murphy, M.N. Haji, J.J. Wilson, The recovery and separation of lithium by using solvent extraction methods, Coord. Chem. Rev. 509 (2024) 215727, https://doi.org/10.1016/j.ccr.2024.215727.

- [23] Y. Han, J. Chen, H. Li, Y. Deng, Comprehensive recovery process of impurities removal and valuable metals co-extraction from simulated leaching solution of spent LIBs with CA12-TBP system, Sep. Purif. Technol. 326 (2023) 124773, https://doi.org/10.1016/j.seppur.2023.124773.

- [24] T. Liu, J. Chen, H. Li, K. Li, An integrated process for the separation and recovery of valuable metals from the spent LiNi0.5Co0.2Mn0.3O2 cathode materials, Sep. Purif. Technol. 245 (2020) 116869, https://doi.org/10.1016/j. seppur.2020.116869.

- [25] J. Tan, K.-X. Liu, W.-S. Deng, Y.-F. Su, Separation of cobalt/lithium in spent NCMbased lithium ion battery leaching solution via reactive extraction-reextraction with microdispersed (G1/L1+G2)/L2 emulsion, J. Power Sources 589 (2024) 233757, https://doi.org/10.1016/j.jpowsour.2023.233757.

- [26] X. Zheng, J. Zhang, J. Shen, J. Guo, X. Jiang, Y. Lei, S. Li, Synergistic extraction of zinc from spent acid using P507-P204: A novel approach for efficient separation, J. Environ. Chem. Eng. 12 (2024) 114515, https://doi.org/10.1016/j.jece: 2024.114515.

- [27] N. Peeters, K. Binnemans, S. Riano, Recovery of cobalt from lithium-ion battery ˜ cathode material by combining solvoleaching and solvent extraction, Green Chem. 24 (2022) 2839–2852, https://doi.org/10.1039/d1gc03776e.

- [28] J. Kang, G. Senanayake, J. Sohn, S.M. Shin, Recovery of cobalt sulfate from spent lithium ion batteries by reductive leaching and solvent extraction with Cyanex 272, Hydrometall. 100 (2010) 168–171, https://doi.org/10.1016/j. hydromet.2009.10.010.

- [29] T. Liu, J. Chen, X. Shen, H. Li, Regulating and regenerating the valuable metals from the cathode materials in lithium-ion batteries by nickel-cobalt-manganese coextraction, Sep. Purif. Technol. 259 (2021) 118088, https://doi.org/10.1016/j. seppur.2020.118088.

- [30] Z. Bian, Y. Feng, H. Li, R. Zhang, New understanding of extraction and separation of vanadium(IV), iron and titanium using iron powder induction-leaching and P204-P507 synergistic extraction, Sep. Purif. Technol. 288 (2022) 120627, https:// doi.org/10.1016/j.seppur.2022.120627.

- [31] B. Han, S. Li, D. Chang, J. Li, T. Li, S. Yang, Y. Chen, H. Zhang, Efficient phenyl phosphate ester extractant synthesis and solvent extraction performance evaluation for transition metals, Sep. Purif. Technol. 336 (2024) 126251, https:// doi.org/10.1016/j.seppur.2023.126251.

- [32] G. Zhang, D. Chen, W. Zhao, H. Zhao, L. Wang, W. Wang, T. Qi, A novel D2EHPAbased synergistic extraction system for the recovery of chromium (III), Chem. Eng. J. 302 (2016) 233–238, https://doi.org/10.1016/j.cej.2016.05.063.

- [33] S. Yun, G. Hwang, Iron removal and valuable metal recovery from spent lithiumion batteries (LIBs) using solvent extraction after bioleaching, J. Ind. Eng. Chem. (2024), https://doi.org/10.1016/j.jiec.2024.10.013.

- [34] S. Zielinski, M. Buca, M. Famulski, Precipitation–stripping processes for heavy metals, Hydrometall. 48 (1998) 253–263, https://doi.org/10.1016/s0304-386x (98)00005-x.

- [35] E. Jorjani, M. Shahbazi, The production of rare earth elements group via tributyl phosphate extraction and precipitation stripping using oxalic acid, Arabian J. Chem. 9 (2016) S1532–S1539, https://doi.org/10.1016/j.arabjc.2012.04.002.

- [36] S.-G. Zhu, W.-Z. He, G.-M. Li, X. Zhou, X.-J. Zhang, J.-W. Huang, Recovery of Co and Li from spent lithium-ion batteries by combination method of acid leaching and chemical precipitation, Trans. Nonferrous Met. Soc. Chin. 22 (2012) 2274–2281, https://doi.org/10.1016/s1003-6326(11)61460-x.

- [37] M. Zhou, J. Shen, Y. Duan, Y. Zuo, Z. Xing, R. Liu, The Le Chatelier’s principle enables closed loop regenerating ternary cathode materials for spent lithium-ion

batteries, Energy Storage Mater. 67 (2024) 103250, https://doi.org/10.1016/j.

ensm.2024.103250.

- [38] J. Zhang, X. Hu, T. He, X. Yuan, X. Li, H. Shi, L. Yang, P. Shao, C. Wang, X. Luo, Rapid extraction of valuable metals from spent LiNixCoyMn1-x-yO2 cathodes based on synergistic effects between organic acids, Waste Manage. (oxford) 165 (2023) 19–26, https://doi.org/10.1016/j.wasman.2023.04.020.

- [39] L. Li, J. Lu, Y. Ren, X.X. Zhang, R.J. Chen, F. Wu, K. Amine, Ascorbic-acid-assisted recovery of cobalt and lithium from spent Li-ion batteries, J. Power Sources 218 (2012) 21–27, https://doi.org/10.1016/j.jpowsour.2012.06.068.

- [40] D. Chen, S. Rao, D. Wang, H. Cao, W. Xie, Z. Liu, Synergistic leaching of valuable metals from spent Li-ion batteries using sulfuric acid- l-ascorbic acid system, Chem. Eng. J. 388 (2020) 124321, https://doi.org/10.1016/j.cej.2020.124321.

- [41] S. Refly, O. Floweri, T.R. Mayangsari, A. Sumboja, S.P. Santosa, T. Ogi, F. Iskandar, Regeneration of LiN1/3Co1/3Mn1/3O2Cathode Active Materials from End-of-Life Lithium-Ion Batteries through Ascorbic Acid Leaching and Oxalic Acid Coprecipitation Processes, ACS Sustainable Chem. Eng. 8 (2020) 16104–16114, https://doi.org/10.1021/acssuschemeng.0c01006.

- [42] X. Chang, M. Fan, C.F. Gu, W.H. He, Q. Meng, L.J. Wan, Y.G. Guo, Selective extraction of transition metals from spent LiNixCoyMn1− x− yO2 cathode via regulation of coordination environment, Angew. Chem. Int. Ed. 61 (2022) e202202558, https://doi.org/10.1002/anie.202202558.

- [43] J.A. Gerlt, 3 Phosphate Ester Hydrolysis, in: Elsevier, 1992, pp. 95-139. [44] B. Grymonprez, R. Lommelen, J. Buss´e, K. Binnemans, S. Riano, Solubility of di-(2- ˜ ethylhexyl)phosphoric acid (D2EHPA) in aqueous electrolyte solutions: Studies relevant to liquid-liquid extraction, Sep. Purif. Technol. 333 (2024) 125846, https://doi.org/10.1016/j.seppur.2023.125846.

- [45] Z. Sun, Z. Zhang, H. Li, Templated synthesis of nano-LiCoO2 cathode for lithiumIon batteries with enhanced rate capability, Mater. Lett. 303 (2021) 130570, https://doi.org/10.1016/j.matlet.2021.130570.

- [46] L. Wang, B. Chen, J. Ma, G. Cui, L. Chen, Reviving lithium cobalt oxide-based lithium secondary batteries-toward a higher energy density, Chem. Soc. Rev. 47 (2018) 6505–6602, https://doi.org/10.1039/c8cs00322j.

- [47] X. Fang, Y. Peng, G. Liu, J. Chen, G. Li, X. Dong, Synergistic effects of co-additives in constructing a robust and Li+-conductive interphase for high-voltage LiCoO2, Energy Storage Mater. (2024) 103942, https://doi.org/10.1016/j. ensm.2024.103942.

- [48] M. Sun, S. Liu, Y. Zhang, M. Liu, X. Yi, J. Hu, Insights into the saponification process of di(2-ethylhexyl) phosphoric acid extractant: Thermodynamics and structural aspects, J. Mol. Liq. 280 (2019) 252–258, https://doi.org/10.1016/j. molliq.2019.02.025.

- [49] H. Liu, K. Xue, W. Zhu, D. Fan, Z. Dong, Y. Wang, J. Qi, Z. Zhu, P. Cui, Cobalt recovery from lithium battery leachate using hydrophobic deep eutectic solvents: Performance and mechanism, Process Saf. Environ. Prot. 190 (2024) 1–10, https:// doi.org/10.1016/j.psep.2024.07.047.

- [50] D.M. Song, J.D. Yu, M.M. Wang, Q.Y. Tan, K. Liu, J.H. Li, Advancing recycling of spent lithium-ion batteries: From green chemistry to circular economy, Energy Storage Mater. 61 (2023) 102870, https://doi.org/10.1016/j.ensm.2023.102870.

- [51] G. Harper, R. Sommerville, E. Kendrick, L. Driscoll, P. Slater, R. Stolkin, A. Walton, P. Christensen, O. Heidrich, S. Lambert, A. Abbott, K. Ryder, L. Gaines, P. Anderson, Recycling lithium-ion batteries from electric vehicles, Nature 575 (2019) 75–86, https://doi.org/10.1038/s41586-019-1682-5.

- [52] K.D. Du, E.H. Ang, X.L. Wu, Y.C. Liu, Progresses in Sustainable Recycling Technology of Spent Lithium-Ion Batteries, Energy Environ. Mater. 5 (2022) 1012–1036, https://doi.org/10.1002/eem2.12271.

- [53] J.B. Dunn, L. Gaines, J.C. Kelly, C. James, K.G. Gallagher, The significance of Li-ion batteries in electric vehicle life-cycle energy and emissions and recycling’s role in its reduction, Energy Environ. Sci. 8 (2015) 158–168, https://doi.org/10.1039/ c4ee03029j.

- [54] C.M. Costa, J.C. Barbosa, R. Gonçalves, H. Castro, F.J. Del Campo, S. LancerosM´endez, Recycling and environmental issues of lithium-ion batteries: Advances, challenges and opportunities, Energy Storage Mater. 37 (2021) 433–465, https:// doi.org/10.1016/j.ensm.2021.02.032.

- [55] Z. Chen, R. Feng, W. Wang, S. Tu, Y. Hu, X. Wang, R. Zhan, J. Wang, J. Zhao, S. Liu, Reaction-passivation mechanism driven materials separation for recycling of spent lithium-ion batteries, Nat. Commun. 14 (2023) 4648.

8
