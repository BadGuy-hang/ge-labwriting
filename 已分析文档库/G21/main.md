# Printed interdigital supercapacitors with alleviated self-discharge and expanded voltage window based on concentrated electrolyte coupled with conjugated configuration

本地 PDF · [原件](inbox.pdf) · [DOI 10.1016/j.est.2025.117380](https://doi.org/10.1016/j.est.2025.117380) · [返回目录](../目录.md)

<!-- Page 1 -->

Journal of Energy Storage 129 (2025) 117380

Contents lists available at ScienceDirect

# Journal of Energy Storage

journal homepage: www.elsevier.com/locate/est

## Research papers

Printed interdigital supercapacitors with alleviated self-discharge and expanded voltage window based on concentrated electrolyte coupled with conjugated configuration

Liankang Ye<sup>1</sup> , Junkai Xiong<sup>1</sup> , Liang Lou , Houqiang Shi , Qihui Guo , Yunqi Li , Lvye Yang , Xuncheng Liu , Ge Xiang<sup>*</sup>

_Department of Materials and Metallurgy, Guizhou University, Guiyang, Guizhou 550025, China_

|A R T I C L E I N F O|A B S T R A C T|
|---|---|
|_Keywords:_<br>High-concentration electrolyte<br>High voltage<br>Self-discharge<br>Directing writing|Despite the rapid development of flexible power sources, current interdigital electrochemical double layer ca-<br>pacitors (EDLCs) are usually limited by severe self-discharge particularly at higher voltage. This study presents a<br>water-in-salt (WiS) based interdigital supercapacitor with conjugated configuration, which effectively mitigates<br>self-discharge while enhancing device stability at expanded voltage window. By coupling high-concentration WiS<br>electrolytes with a conjugated electrode configuration, we demonstrate that the WiS electrolyte widens the<br>voltage window by suppressing water electrolysis. Furthermore, the conjugated electrode configuration signif-<br>icantly mitigates parasitic discharge by diminishing concentration gradients at both cathode-electrolyte and<br>anode-electrolyte interfaces. The interdigitated electrode configuration was manufactured through an extrusion-<br>based direct ink writing technique, demonstrating exceptional mass loading capacity (30.0±5.0 mg⋅cm<sup>−2</sup>). Our<br>WiS-based conjugated devices offer 14.7 times longer time to decay to half of the initial voltage compared to<br>traditional activated carbon (AC) based EDLC devices. Our strategy for suppressing self-discharge based on the<br>coupling of water-in-salt and conjugated structures is expected to be generally applicable to various interdigital<br>devices.|

## **1. Introduction**

Flexible supercapacitors with high energy density, power density and stability are crucial for wearable applications [1–4]. However, a detrimental issue in flexible supercapacitors is self-discharge, where voltage and energy decay rapidly even in the open-circuit state over time. This self-discharge effect can result in unwanted loss of energy, limiting its practical application in scenarios like implantable blood pressure monitoring, Cardiac pressure monitoring, Cochlear implant and Muscle stimulator [5–8]. Noteworthy, self-discharge is usually more serious at high voltage [9]. As a result, addressing the self-discharge issue for flexible supercapacitors with expanded voltage window is critical for the simultaneous achievement of high energy density, power density and stability to meet the demands for wearable energy storage solutions [10–12].

Current strategies to mitigate self-discharge primarily focus on optimizing the properties of device components, such as electrodes and

electrolytes [13–16]. Typical methods include developing electrodes with specific surface characteristics, synthesizing viscous electrolytes to inhibit carrier diffusion, and designing separators with selective permeability [17–22]. These methods are effective but limited to specific materials systems. Recently, a general strategy based on designing device configuration based on coupling pairs of pseudocapacitive materials with pre-inserted charge carrier to form conjugated configurations has been reported to be generally effective for suppressing selfdischarge [23–25]. The functioning mechanism relies on the constant concentration (which will be depleted for conventional EDLCs) of charge carrier during charging/discharging and simplified (reduced asymmetry compared to EDLCs with different reaction environment on the cathode and anode side) reaction environment. The applicability of this strategy is not limited to specific materials, thus offering general compatibility with other strategies for suppressing self-discharge. However, current conjugated device is limited to relatively low voltage windows ( _<_ 0.6 _V_ ) [23–26]. This problem is particularly

- Corresponding author.

> _E-mail address:_ xge@gzu.edu.cn (G. Xiang).

> 1 Liankang Ye and Junkai Xiong contributed equally to this work.

https://doi.org/10.1016/j.est.2025.117380 Received 1 April 2025; Received in revised form 13 May 2025; Accepted 5 June 2025 Available online 6 June 2025

2352-152X/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

<!-- Page 2 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

challenging for devices using aqueous electrolytes.

Aqueous electrolytes, compared to organic electrolytes and ionic liquids, offer several advantages such as environmental friendliness, safety, and cost-effectiveness [27–29]. However, the stable operating voltage of conventional aqueous electrolytes is generally limited by the thermodynamic decomposition voltage of water [30,31]. Highconcentration WiS electrolytes have emerged as a promising solution [27,32–34]. WiS electrolytes break the thermodynamic constraints of water by significantly suppressing the activity of water molecules and the formation of hydrated solids [35,36]. Noteworthy, recent research has reported that regulating the diffusion process of charge carrier is crucial for alleviating self-discharge [23]. The introduction of WiS electrolyte is thus expected to be theoretically effective to couple with conjugated configuration design of device to simultaneously realize supercapacitor devices with low self-discharge rate and expanded electrochemical window. However, this has not been reported potentially because of the challenging in finding suitable materials system and device configuration.

Herein, we report the application of high-concentration aqueous LiCl electrolyte used in printed interdigital supercapacitors with conjugated configuration, achieving a voltage window exceeding 1.23 _V_ while simultaneously suppressing self-discharge behavior at high voltages. Compared to traditional EDLC devices and conjugated interdigital devices using conventional electrolytes, our WiS electrolyte not only enables a higher operating voltage but also exhibits superior self-discharge resistance. DFT simulation and theoretical analysis indicates the enhanced performance can be attributed to several factors: [1] reduced activity of water molecules. [2] The constant concentration of charge carriers and thus decreased concentration gradients. [3] Regulated ion diffusion in highly concentrated electrolyte. A high-loading extrusion printing strategy enabled the fabrication of conjugated interdigital supercapacitors, delivering exceptional areal energy (325.0 μWh cm<sup>−2</sup> ) and power densities (4947.1 μW cm<sup>−2</sup> ) under a 10 mA cm<sup>−2</sup> current density. Noteworthy, our WiS-based conjugated interdigital devices exhibit significant improvement in alleviating self-discharge, with the time to decay to half of the initial voltage being 14.7 times longer than that of traditional EDLC devices. To demonstrate the high compatibility for practical application due to the high loading, expanded voltage window and alleviated self-discharge, we integrated the conjugated interdigital supercapacitors with a solar cell to power a self-sustained pressure sensor (PS). The conjugated configuration coupled with highly concentrated electrolyte is expected to provide a general solution for flexible devices.

## **2. Experimental section**

### _2.1. Material synthesis_

### _2.1.1. Synthesis of the δ-MnO2 active material_

Through a sol-gel synthesis process, δ-MnO2 powder was successfully synthesized. A representative procedure involved dissolving 0.948 g of KMnO4 (99.5 %, Energy Chemical) in 35 mL of deionized water. To this solution, 0.169 g of MnSO4⋅H2O (99 %, Energy Chemical) was subsequently introduced. The mixture was stirred for 1 h at room temperature before being transferred into a Teflon-lined autoclave, where it was heated at 160<sup>◦</sup> C for 12 h. Following cooling, the precipitate was repeatedly washed with alternating deionized water and absolute ethanol, followed by multiple filtration steps. The resulting material was then dried at 60<sup>◦</sup> C under ambient conditions overnight.

### _2.1.2. Synthesis of PVA/LiCl gel electrolyte_

The PVA/LiCl gel electrolyte was synthesized through a controlled dissolution process. Initially, varying quantities of LiCl (99 %, Macklin) were dissolved in 10 mL deionized water under continuous stirring for 10 min at room temperature. Subsequently, 2 g of PVA (Mw = 67,000, Macklin) was introduced into the solution under mild stirring (avoid

vigorous mechanical mixing) at 80<sup>◦</sup> C to achieve homogeneous gel formation.

### _2.2. Preparation of δ-MnO2 active material ink_

The PVDF powder was first dissolved in NMP (99 %, Canrd) by continuous stirring at 25<sup>◦</sup> C for 12 h to form a clear solution. To control the solution’s flow properties, two different concentrations of PVDFNMP mixtures (3 wt% and 6 wt%) were prepared separately. These solutions were then combined in specific volume ratios (typically 2:1 for 3 wt%:6 wt%) to achieve the desired viscosity for printing applications. The printable ink was prepared by thoroughly mixing the PVDF-NMP solutions with active material powders, along with conductive additives including acetylene black (AB, Canrd) and multi-walled carbon nanotubes (MWCNT, 99.5 %, XFNANO). The composition of the final mixture was carefully controlled to maintain a weight ratio of 80:10:5:5 for active materials: PVDF: AB: MWCNT, ensuring optimal performance characteristics.

### _2.3. Dispensing printing of conjugately configured interdigital supercapacitors_

The fabrication process was conducted using a precision microelectronic printing system (JBZX-400Q, Beijing Jingbai Zhuoxian Technology Co.,LTD, China). The printer’s operational parameters, including air pressure (0–300 kPa), nozzle velocity (0.5–4 mm s<sup>−1</sup> ), and printing height (0.1–1 mm), were precisely controlled during deposition. A 200 μm PET substrate was mounted on the printing stage as the base material. The conductive layer was initially deposited using commercial silver glue (Shenzhen Saiya electronic paste Co., LTD, China) through a 510 μm diameter nozzle, with optimized printing conditions of 70 kPa pressure, 4.0 mm s<sup>−1</sup> nozzle speed, and 130 μm layer thickness. The printing pattern was generated by converting a digital interdigital electrode design into machine-readable movement coordinates. Following the current collector deposition, the substrate was thermally treated at 65<sup>◦</sup> C for 50 min on a hot plate. The cathode and anode materials were subsequently printed simultaneously on designated areas of the interdigital structure, with appropriate parameter adjustments for each material. The completed electrodes underwent final curing in a vacuum oven at 60<sup>◦</sup> C for 12 h, achieving an active material loading of 30.0 ± 5.0 mg cm<sup>−2</sup> . Electrical connections were established by attaching copper wires to the electrode terminals using conductive silver adhesive for subsequent electrochemical characterization.

### _2.4. Materials characterization and electrochemical tests_

### _2.4.1. Materials characterization_

We used X-Ray Diffraction (XRD, Rigaku Ultima IV) to examine the phase. The Scanning Electron Microscope (SEM, ZEISS Sigma 300) was employed to observe the morphology. Transmission Electron Microscopy (TEM, JEOL JEM-F200) was used to conduct further studies on the microstructure of the nanocomposites. For Raman spectroscopy analysis, we utilized a high-resolution Raman spectrometer (LabRAMHR800), which was equipped with a 532 nm excitation laser and a 50× long working distance objective. The Nicolet iS50 spectrometer (Thermo Fisher Scientific) was used to carry out the FTIR spectroscopy examination.

### _2.4.2. Electrochemical measurement_

Prior to electrochemical characterization, all cells underwent a 24-h aging. Battery performance evaluation, including self-discharge and cycling tests, was conducted using a multi-channel battery testing system (LAND CT3001A). All self-discharge tests were conducted in a temperature-stabilized room (25 ± 0.5<sup>◦</sup> C), with relative humidity naturally maintained at 40–60 % due to the building’s HVAC system. Devices were vacuum-sealed in laminated aluminum-polymer pouches

2

<!-- Page 3 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

immediately after electrolyte filling. Electrochemical analysis was performed using a CHI 660E electrochemical workstation (CH Instruments Ins), which enabled cyclic voltammetry and impedance spectroscopy measurements. The pre-lithiation process was carried out in a threeelectrode configuration, employing a 20 M LiCl aqueous electrolyte with platinum and Ag/AgCl serving as counter and reference electrodes, respectively. The lithiation degree was precisely controlled through voltage stabilization at predetermined values. For interdigital electrodes, pre-lithiation was achieved by electrically connecting the positive and negative terminals using copper wire, followed by the same electrochemical treatment as single electrodes.

### _2.5. Computational methods_

The density functional theory (DFT) simulations were conducted via the Materials Studio 2020 computational package. Solution models of 0 mol/kg (pure water), 1 mol/kg and 20 mol/kg LiCl in water were constructed by Amorphous Cell module. Forcite module using COMPASS II force field was chosen for further calculations. The structure was firstly geometrically optimized. The energy of the system was minimized by conducting a quick NVT molecular dynamics. Thereafter, 2 ns of molecular dynamics (MD) calculations under NPT condition were carried out. The temperature of the system was set to 298 K and the pressure of the system was set to 1.013 × 10<sup>−4</sup> GPa. The first nanosecond of MD was

**Fig. 1.** Schematic illustration showing our conjugated device using WiS electrolyte shows effective suppression of self-discharge with expanded voltage window. (a) shows the different voltage window, leakage current, and ion movement during or after charging for various types of devices. (b) The self-powered pressure sensor system by extrusion printing.

3

<!-- Page 4 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

used to equilibrate the system, the second nanosecond of MD was used for data collection. Throughout the simulation process, the simulation time step was selected as 1 fs while the atomic coordinate and system energy were saved every 10 ps.

## **3. Results and discussions**

_3.1. Comparison of self-discharge and voltage windows of different device types of devices and fabrication method of self-powered integrated system_

Although printed miniaturized interdigital supercapacitors have several advantages [37,38], traditional carbon-based devices also offer benefits like a long cycle life, eco-friendliness, and a broad operating temperature range [39–41]. Moreover, these devices experience notable self-discharge, particularly at high voltages. This is because of the instability resulting from asymmetric reactions at both electrodes and the depletion of ions in the electrolyte when in a charged condition. The recent emergence of conjugated interdigital supercapacitors provide a promising strategy for reducing self-discharge [23]. The concentration of charge carrier during the functioning process remains constant (which would be depleted in conventional EDLCs) during charging,

thereby showing general effectiveness for alleaviating self-discharge. However, the voltage window of existing conjugated devices with traditional aqueous electrolytes is usually limited to below 0.6 _V_ due to the thermodynamic decomposition voltage of water (Fig. 1a), which restricts the energy density. Herein, we implemented WiS electrolyte in conjugated devices for alleviating self-discharge at expanded voltage range. This not only expands the voltage window of the conjugated devices beyond 1.23 _V_ while mitigating severe self-discharge caused by concentration gradients (Fig. 1a). As a result, our WiS-based conjugated interdigital supercapacitors exhibit improved energy density while significantly reducing self-discharge. The fabrication method based on direct extrusion is highly efficient and designable, which can be easily integrated with other units to achieve desired functions. As an example, a solar cell and pressure sensor (PS) can be integrated, demonstrating a flexible, self-powered, and integrated microsystem for pressure monitoring (Fig. 1b). The combination of conjugated configuration and highly concentrated electrolyte offers a promising solution for flexible energy storage devices with higher areal energy density at alleviated self-discharge.

**Fig. 2.** (a-e) demonstrates that the direct extrusion strategy is compatible for patterning the inks on a variety of substrates with different surface properties. (f and g) show the printed interdigital devices bent at 30<sup>◦</sup> and 90<sup>◦</sup> . (h and i) gives the snapshots of equilibrium trajectories of (h) 1 m and (i) 20 m LiCl electrolytes. Atom colors: Li, purple; Cl, green; O, red; H, white. (j) is the MSD versus time for pure water, 1 m and 20 m LiCl electrolyte. (k) gives the Raman spectra of 1, 5, 10, 15 and 20 m PVA/LiCl electrolytes compared with pure H2O. (l) Raman spectra of 1 and 20 m LiCl aqueous electrolytes without PVA.

4

<!-- Page 5 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

### _3.2. General feasibility of the dispensing printing protocol and physicochemical properties of water-in-LiCl electrolyte_

To achieve sufficient energy density, electrochemical energy storage devices typically require high loading. In this study, we employ a direct ink writing technique for efficient fabrication of patterned electrodes. The process starts with designing an interdigital configuration using BitsAssembler software. The active material ink, with suitable rheological properties, ensures efficient electrode printing (Fig. S1). As shown in Figs. 2a-b, the electrode fabrication employs a two-step printing protocol: initial silver current collector formation succeeded by active material slurry deposition, achieving 30.0 ± 5.0 mg cm<sup>−2</sup> mass loading within one processing cycle. Finally, a PVA/LiCl polymer gel electrolyte is deposited onto the patterned electrode surfaces to complete the device assembly. Such direct extrusion printing is much more efficient (for achieving high loading) and compatible (less rigorous on the property of the slurry) than conventional inkjet printing method. The printed interdigital electrodes did not detach even when being bent at 90<sup>◦</sup> . The proposed printing technique can generate well-defined patterns on a variety of substrates (Fig. 2c-g) with diverse properties and structures, demonstrating its broad applicability across different scenarios.

To further understand the mechanism for suppressing self-discharge in concentrated electrolyte, we used molecular dynamics (MD) simulations to compare the molecular structure between low and highconcentration LiCl electrolytes (Figs. 2 h-i and S2). The concentration of electrolytes was expressed by molality (mol/kg, which means x mol salt versus 1 kg H2O), which was abbreviated as ‘m’. As the concentration of LiCl increases, the number of free water molecules around the salt ions decreased. The mean O square displacement (MSD) shows significant decrease when increasing the concentration of LiCl (Fig. 2j). We further calculated the radical distribution functions of the particles (Fig. S3). It shows that compared to 1 m electrolyte, the highly concentrated 20 m electrolyte shows higher number of coordinated Cl<sup>−</sup> around Li<sup>+</sup> and lower number of coordinated O around Li<sup>+</sup> . This indicates ultra-high concentration of LiCl results in the decreased number of water molecules in the solvent shell of cation/anions (which is replaced by anions/cations). Interestingly, we also observed that 20 m electrolyte shows higher number of coordinated H around O and lower number of coordinated O around Li<sup>+</sup> . This is contradictory to previous study on highly concentrated WiS based on LiBr [42]. Such phenomenon might be due to the smaller radius and higher electronegativity of Cl<sup>−</sup> compared to Br<sup>−</sup> is more favorable to form ionic pair with Li<sup>+</sup> and therefore higher chance to form clusters. The above results indicate the higher concentration of salt results lower mobility of lower activity of water molecules, which is beneficial for expanding the voltage window of the electrolyte.

The theoretical calculations match experimental observations in Raman (Fig. 2 k) and Fourier-transform infrared (FTIR) spectra (Fig. S4). A broad O–H stretching band appeared in pure water in both Raman and FTIR spectra. The Raman spectra of LiCl/gel electrolytes (Fig. 2 k) show additional peak at the 2750–3000 cm<sup>−1</sup> compared to the aqueous electrolyte (Fig. 2 l). The increasing of LiCl content is accompanied with the weakened O–H stretching band (3400–3500 cm<sup>−1</sup> ). For 20 m electrolyte, a sharp peak at 3452 cm<sup>−1</sup> remained in the Raman spectrum (Fig. 2 k). Likewise, for the FTIR spectra (Fig. S4), stretching vibration peaks of 3200–3400 cm<sup>−1</sup> shifted to higher wavenumbers. These indicate the water molecules coordinates with Li<sup>+</sup> upon increasing the concentration of the salt.

Prior to device fabrication, comprehensive analyses were conducted to evaluate the structural and electrochemical characteristics of the electrode components. X-ray diffraction analysis (Fig. S5) confirmed the phase purity of both synthesized δ-MnO2 and activated carbon (AC) materials. Microstructural characterization via electron microscopy (Fig. S6) revealed the distinctive nanosheet architecture of δ-MnO2, consistent with its layered crystalline framework. Initial electrochemical assessments of δ-MnO2 were carried out in a standard three-electrode

configuration employing platinum counter electrodes, Ag/AgCl reference electrodes, and LiCl aqueous electrolytes of varying concentrations. Due to the solubility limit of LiCl, the aqueous LiCl electrolyte was prepared at an upper limit concentration of 20 m (Fig. S7). The electrochemical characterization through cyclic voltammetry (CV) and impedance spectroscopy (EIS) revealed distinct charge storage mechanisms: δ-MnO2 demonstrated clear pseudocapacitance behavior, whereas activated carbon (AC) primarily exhibited electric double-layer capacitor characteristics. The galvanostatic charge/discharge (GCD) (Figs. S8–10) and cycling (Figs. S9, 11) performances are consistent with those observed in similar studies [43–46]. The electrochemical capacity showed progressive enhancement throughout the first 100 chargedischarge cycles, aligning with the well-documented electrode activation process in energy storage systems [47–49]. To assess the selfdischarge process, we monitored the variations in the open-circuit potential (OCP) during the aging period (Fig. S12a and S13a). In addition, we examined the leakage current. This was done by documenting the current at a steady voltage of 1.0 _V_ over 24 h (Figs. S12b, c and S13b, c). The outcomes suggest that, for the initial 1400 min, the leakage current of δ-MnO2 was on a par with that of AC. However, after reaching a stable state, the leakage current became negligible ( _<_ 0.03 mA). Additionally, these results show that when increasing the concentration of the electrolyte from 1 m to 20 m, the leakage currents are all small enough ( _<_ 10 μA) and show negligible difference.

### _3.3. Electrochemical performance of conjugated interdigital supercapacitors_

To utilize the pseudocapacitive properties of δ-MnO2, we created an interdigital supercapacitor with a conjugated design. Firstly, in a threeelectrode system, the δ-MnO2 active materials were pre-lithiated to the needed state of charge. For instance, both the cathode and anode were pre-lithiated to the half-lithiation state. The electrodes were shortcircuited, cycled for five cycles, and then held at a constant voltage to reach the target state of charge. Afterward, the electrodes were separated to form the interdigital device with a LixMnO2 vs. Li1-xMnO2 configuration. This particular configuration enables the same kind of charge carriers to move between the electrodes. As a result, it greatly simplifies the reaction environment and prevents ion depletion in the electrolyte, a common issue in traditional EDLCs. Fig. S14 shows the cyclic voltammetry (CV) curves of for the conjugated device using pairs of prelithiated LixMnO2 vs. Li1-xMnO2 at a scan rate of 10 mV s<sup>−1</sup> . They all show typical shapes of distorted rectangular, which is similar to common pseudocapacitive devices. The electrochemical evaluation validated the operational functionality of our conjugated interdigital architecture. Comprehensive characterizations including GCD, CV, and EIS were systematically recorded (Figs. S15-S16), and their cyclic performance (Fig. S17). For the device using 1 m PVA/LiCl gel electrolyte, the charge/discharge curve indicates the device cannot work properly at the given voltage range (Fig. 3a). When this device was charged at a relatively low current density (0.6 mA cm<sup>−2</sup> ), the device cannot be charged to required cut-off voltage and failed after 120 min of charging (Fig. 3b). We further tested the device at a relatively higher current density (3 mA cm<sup>−2</sup> ) and smaller range of cut-off voltage (0–1.0 _V_ ). The 1 m device shows very low ratio between the discharging versus the charging time. These indicate the voltage window of the conjugated device using 1 m electrolyte was limited to 0.6 _V_ (above which the current becomes significant) due to oxygen evolution reaction (Fig. 3c). Therefore, the following tests excludes the device based on 1 m PVA/ LiCl gel electrolyte. Additionally, we studied the device based on pairs of pristine MnO2 without prelithiation using 20 m electrolyte (Fig. 3d). The voltage-time profile for the device initially charged to 1.5 V shows its voltage dropped significantly faster within the first 100 min upon aging. This can be attributed to severe side reaction because the SoC of the cathode and anode does not align with the requirement and thus causing over charging/discharging of the counter electrode when discharging/

5

<!-- Page 6 -->

_Journal of Energy Storage 129 (2025) 117380_

**Fig. 3.** Electrochemical characteristics of conjugated interdigital supercapacitors. (a) Charge and discharge curve of conjugated interdigital supercapacitors with 1 m P _V_ A/LiCl gel electrolyte. (b) Enlarged view of (a) shows the failure for the device. (c) Charge and discharge curve of conjugated interdigital supercapacitors at 3 mA cm<sup>−2</sup> . (d) Self-discharge curve of the printed interdigital device using pairs of pristine active MnO2 without prelithiation. (e) Self-discharge curve of traditional EDLCs. (f and g) Self-discharge curves (f) and leakage current curves (g) of conjugated devices using P _V_ A/LiCl gel electrolyte with different concentrations under 1.0 V testing conditions. (h) Magnified view of (g).

6

<!-- Page 7 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

charging the one electrode. Therefore, in our subsequent research, we assessed the stability of the supercapacitor by evaluating the decay of the open-circuit potential (OCP) of the conjugated interdigital device with gel electrolytes (ranging from 5 to 20 m) (Fig. 3e and f). First, we conducted 10 charge-discharge cycles to stabilize the conjugated interdigital supercapacitors. Then, we kept them at a voltage of 1.5 _V_ for 2 h. After that, we let the supercapacitors age and recorded the voltage-time curve. For device using 20 m gel electrolyte, the half-value period for the voltage (drop from 1.5 V to 0.75 V) is about 735 min, which is 14.7times longer than conventional AC/AC (50 min) symmetric supercapacitors and also longer than devices using less concentrated electrolytes. To evaluate the operational reliability of these interdigital supercapacitors in high-concentration electrolyte environments, leakage current measurements were conducted under a constant voltage of 1.0 _V_ . This methodology allowed for quantitative characterization of the self-discharge behavior, with corresponding data presented in Fig. 3g

and h. The results clearly show that, once stabilized, the devices all show leakage currents around 50 μA, which is lower than that of traditional EDLCs (Fig. S18) based on pairs of AC. Such results indicate devices using the gel electrolyte could work properly below 1.0 V (similar leakage currents for devices using electrolyte with different concentration), but higher concentration is required when working at higher voltage (more stable voltage-time profile for devices using 20 m electrolyte). These results provide solid evidence for the successful suppression of self-discharge at expanded voltage window by the combination of conjugated configuration and highly concentrated electrolyte.

To meet practical application requirements, we investigated the direct printing of electrochemical devices with customizable electrical configurations. The integration capability was demonstrated through series and parallel connections of individual units. GCD analysis revealed that series-connected devices exhibited a doubled operational

**Fig. 4.** (a) GCD profiles at 3.2 mA for series-connected printed interdigital supercapacitors. (b) GCD profiles at 3.2 mA for parallel-connected printed interdigital supercapacitors. The CV curves of the series-connected (c) or parallel-connected (d) conjugate interdigital supercapacitors at a scan rate of 50 mV s<sup>−1</sup> . (e) is the digital photo showing an LED lit by the series connected device. (f, g, h) are the GCD (f), CV (g), self-discharge curve (h). (i) compares the self-discharge rate of our conjugated interdigital supercapacitor with previously reported works. Leakage current curve (j) of the conjugate interdigital device using PVA/LiCl gel electrolyte under different bending states, respectively.

7

<!-- Page 8 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

voltage window (1.5–3.0 V, Fig. 4a), while parallel-connected configurations showed a two-fold increase in discharge duration at constant current density (Fig. 4b). These findings were further supported by CV measurements (Fig. 4c and d). The successful implementation of these configurations confirms the versatility of our direct writing approach for fabricating integrated energy storage devices with tailored electrical properties. For direct visualization, the series connected device was used to power an LED (Figs. 4e). Additionally, we demonstrated that the brightness of the LED remains stable when being bent (see the demonstration in Mov. 1), proving that our WiS-based conjugated interdigital devices have robust mechanical and electrochemical performance. As shown in Fig. 4f and g, when increasing the bending angle from 0<sup>◦</sup> to 45<sup>◦</sup> , no observable changes occur in the CV and GCD curves for our WiSbased conjugated interdigital devices, indicating excellent electrochemical stability under various bending conditions. Furthermore, as shown in Fig. 4h and j, the self-discharge and leakage current of our

devices changed only slightly under bending, demonstrating their outstanding electrochemical stability. With systematic comparison with previously reported symmetric supercapacitors using conventional electrolytes, Our WiS-based conjugated interdigital devices, fabricated through direct extrusion writing (see Table S1 for detailed data and Fig. 4i) [32,50–56], demonstrate high areal loading (up to approximately 30.0 mg cm<sup>−2</sup> ) and offer impressive areal energy density (325.0 μWh cm<sup>−2</sup> ) and power density (4947.1 μW cm<sup>−2</sup> ) at a current density of 10 mA cm<sup>−2</sup> (see Table S2 for detailed data) [57–63]. Accompanied with the suppressed self-discharge, our strategy based on the coupling of WiS electrolyte and conjugated device configuration could be generally applicable to achieve advantageous performance in applications which require high retained energy density upon aging.

**Fig. 5.** The self-powered integrated system for pressure monitor. (a) Schematic illustration demonstrating the testing and application of the self-powered pressure sensor under pressure. (b) Current-voltage curve of the solar cell. (c) Comparison of discharge curves for devices after being charged by sunlight under different conditions and durations. (d and e) show the current (d) and voltage (e) response of the self-powered pressure sensing system under external pressure.

8

<!-- Page 9 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al.  Journal of Energy Storage_

### _3.4. Integration into a self-powered supercapacitors-sensor microsystem_

The advent of the smart era brings a strong interest in miniaturized smart products for being integrated into chips or flexible substrates. Such power-hungry smart devices require external power sources. Typically, electronic devices and power sources are connected through external wires with bulky power supplies, hindering the development of flexible, wearable, and portable smart devices. Our strategy is capable for fabricating energy devices with suppressed self-discharge, high loading and easy patterning, thus enabling the integration into smart flexible devices. Here we demonstrate the feasibility of integrating such device with functional units including solar cell and pressure sensor (PS) in a micro-system application. We used δ-MnO₂ ink to continuously print conjugated interdigital supercapacitors flexible PET substrates. The same extrusion printing method is used to print the PS using SENSEP300 ink. The interconnection between the conjugated interdigital device and the sensor was directly printed with silver paste ink, enabling their planar integration. A commercial solar cell providing power is further integrated (Figs. 5a). Remarkably, the commercial solar cell had an open-circuit voltage of approximately 3.04 _V_ and a short-circuit current density of 2.37 mA cm<sup>−2</sup> (Fig. 5b) under sunlight, which is sufficient to charge a single conjugated interdigital supercapacitor. When the supercapacitor was charged by the solar cell under light, it showed a constant current discharge process at a current density of 0.6 mA cm<sup>−2</sup> (Fig. 5c). Such self-powered system is expected to have potential application in medical monitoring. Fig. 5d shows the response of the integrated device for monitoring the movement of diabetic patients who are usually suffered with nerve injury and thus easily exposed to dangerous conditions without perception. When pressure was applied to the micro-system, the sensor responded quickly and stably, generating corresponding current and voltage signals (Fig. 5d and e). This response could alert patients for possible hazards such as stepping on an sharp object, for timely medical intervention. These results demonstrate the feasibility, uniqueness, and application potential of our printed integrated micro-system.

## **4. Conclusion**

To realize alleviated self-discharge of flexible devices with high areal energy density, we demonstrate the WiS based conjugated interdigital supercapacitors exhibit enhanced performance due to the combined benefits of high-concentration electrolytes and conjugated configuration for device design. The WiS electrolyte expands the voltage window by reducing water electrolysis and improving stability, while the conjugated configuration design for device minimizes self-discharge. The extrusion printing technique demonstrates superior capability in achieving high mass loading, thereby delivering a remarkable areal energy density of 325.0 μWh cm<sup>−2</sup> and power density of 4947.1 μW cm<sup>−2</sup> under operational conditions of 10 mA cm<sup>−2</sup> current density. The fabricated devices exhibit remarkable electrochemical stability and mechanical flexibility. These characteristics render them well-suited for applications in wearable and flexible electronic devices. We demonstrate the successful integration for the device with a pressure sensor and solar cell into a self-powered microsystem. These findings establish WiSbased conjugated supercapacitors as a viable strategy for simultaneously suppressing self-discharge in interdigitated electrode architectures and achieving exceptionally high energy density, thereby demonstrating their potential as a generalizable platform for advanced energy storage systems.

Supplementary data to this article can be found online at https://doi. org/10.1016/j.est.2025.117380.

### **CRediT authorship contribution statement**

**Liankang Ye:** Writing – original draft, Validation, Investigation. **Junkai Xiong:** Software. **Liang Lou:** Supervision. **Houqiang Shi:**

Resources. **Qihui Guo:** Project administration. **Yunqi Li:** Formal analysis. **Lvye Yang:** Data curation. **Xuncheng Liu:** Methodology. **Ge Xiang:** Writing – review & editing, Funding acquisition, Conceptualization.

### **Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

### **Acknowledgements**

This work was supported by the National Natural Science Foundation of China (52262030) and Natural Science Foundation of Guizhou Science and Technology Department (QKHJC-ZK[2024]-ZD024). Natural Science Research Project of Guizhou Provincial Department of Education ([2022]041).

### **Data availability**

Data will be made available on request.

## **References**

- [1] K. Keum, J.W. Kim, S.Y. Hong, J.G. Son, S.-S. Lee, J.S. Ha, Flexible/stretchable supercapacitors with novel functionality for wearable electronics, Adv. Mater. 32 (51) (2020), https://doi.org/10.1002/adma.202002180.

- [2] L. Liu, Y. Yu, C. Yan, K. Li, Z. Zheng, Wearable energy-dense and power-dense supercapacitor yarns enabled by scalable graphene-metallic textile composite electrodes, Nat. Commun. 6 (2015), https://doi.org/10.1038/ncomms8260.

- [3] M.R. Benzigar, V.D.B.C. Dasireddy, X. Guan, T. Wu, G. Liu, Advances on emerging materials for flexible supercapacitors: Current trends and beyond, Adv. Funct. Mater. 30 (40) (2020), https://doi.org/10.1002/adfm.202002993.

- [4] J. He, L. Cao, J. Cui, G. Fu, R. Jiang, X. Xu, C. Guan, Flexible energy storage devices to power the future, Adv. Mater. 36 (4) (2024), https://doi.org/10.1002/ adma.202306090.

- [5] S.-Y. Yang, V. Sencadas, S.S. You, N.Z.-X. Jia, S.S. Srinivasan, H.-W. Huang, A. E. Ahmed, J.Y. Liang, G. Traverso, Powering implantable and ingestible electronics, Adv. Funct. Mater. 31 (44) (2021), https://doi.org/10.1002/ adfm.202009289.

- [6] H. Ouyang, Z. Liu, N. Li, B. Shi, Y. Zou, F. Xie, Y. Ma, Z. Li, H. Li, Q. Zheng, X. Qu, Y. Fan, Z.L. Wang, H. Zhang, Z. Li, Symbiotic cardiac pacemaker, Nat. Commun. 10 (2019), https://doi.org/10.1038/s41467-019-09851-1.

- [7] N.R. Chodankar, S.V. Karekar, M. Safarkhani, A.M. Patil, P.A. Shinde, R. B. Ambade, J.-K. Kim, Y.-K. Han, Y.-S. Huh, A. al Ghaferi, E. Alhajri, Revolutionizing implantable technology: Biocompatible supercapacitors as the future of power sources, Adv. Funct. Mater. 34 (42) (2024), https://doi.org/ 10.1002/adfm.202406819.

- [8] Y. Lee, V.K. Bandari, Z. Li, M. Medina-Sanchez, M.F. Maitz, D. Karnaushenko, M. V. Tsurkan, D.D. Karnaushenko, O.G. Schmidt, Nano-biosupercapacitors enable autarkic sensor operation in blood, Nat. Commun. 12 (1) (2021), https://doi.org/ 10.1038/s41467-021-24863-6.

- [9] Z. Huang, A. Chen, F. Mo, G. Liang, X. Li, Q. Yang, Y. Guo, Z. Chen, Q. Li, B. Dong, C. Zhi, Phosphorene as cathode material for high-voltage, anti-self-discharge zinc ion hybrid capacitors, Adv. Energy Mater. 10 (24) (2020), https://doi.org/ 10.1002/aenm.202001024.

- [10] J. Wan, T. Lv, Y. Liu, X. Wang, Y. Yang, Z. Chen, Y. Qi, S. Cao, T. Chen, Flexible asymmetric supercapacitors with extremely slow self-discharge rate enabled by a bilayer Heterostructure polymer electrolyte, Adv. Funct. Mater. 32 (16) (2022), https://doi.org/10.1002/adfm.202108794.

- [11] K. Gong, H. Lee, Y. Choi, G. Jung, K. Keum, J.W. Kim, J.S. Ha, A flexible supercapacitor with high energy density and wide range of temperature tolerance using a high-concentration aqueous gel electrolyte, Electrochim. Acta 475 (2024), https://doi.org/10.1016/j.electacta.2023.143585.

- [12] S. Zheng, J. Ma, K. Fang, S. Li, J. Qin, Y. Li, J. Wang, L. Zhang, F. Zhou, F. Liu, K. Wang, Z.-S. Wu, High-voltage potassium ion Micro-supercapacitors with extraordinary volumetric energy density for wearable pressure sensor system, Adv. Energy Mater. 11 (17) (2021), https://doi.org/10.1002/aenm.202003835.

- [13] Q. Yang, Z. Huang, X. Li, Z. Liu, H. Li, G. Liang, D. Wang, Q. Huang, S. Zhang, S. Chen, C. Zhi, A wholly degradable, rechargeable Zn-Ti3C2 MXene capacitor with superior anti-self-discharge function, ACS Nano 13 (7) (2019) 8275–8283, https:// doi.org/10.1021/acsnano.9b03650.

- [14] Z. Wang, Z. Xu, H. Huang, X. Chu, Y. Xie, D. Xiong, C. Yan, H. Zhao, H. Zhang, W. Yang, Unraveling and regulating self-discharge behavior of Ti3C2Tx MXenebased supercapacitors, ACS Nano 14 (4) (2020) 4916–4924, https://doi.org/ 10.1021/acsnano.0c01056.

9

<!-- Page 10 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

- [15] Q. Zhang, C. Cai, J. Qin, B. Wei, Tunable self-discharge process of carbon nanotube based supercapacitors, Nano Energy 4 (2014) 14–22, https://doi.org/10.1016/j. nanoen.2013.12.005.

- [16] S.M. Al-Mahmoud, J.W. Dibden, J.R. Owen, G. Denuault, N. Garcia-Araez, A simple, experiment-based model of the initial self-discharge of lithium-Sulphur batteries, J. Power Sources 306 (2016) 323–328, https://doi.org/10.1016/j. jpowsour.2015.12.031.

- [17] E. Mourad, L. Coustan, P. Lannelongue, D. Zigah, A. Mehdi, A. Vioux, S. A. Freunberger, F. Favier, O. Fontaine, Biredox ionic liquids with solid-like redox density in the liquid state for high-energy supercapacitors, Nat. Mater. 16 (4) (2017) 446–453, https://doi.org/10.1038/nmat4808.

- [18] S. Nohara, H. Wada, N. Furukawa, H. Inoue, C. Iwakura, Self-discharge characteristics of an electric double-layer capacitor with polymer hydrogel electrolyte, Res. Chem. Intermed. 32 (2006) 491–496, https://doi.org/10.1163/ 156856706777973826.

- [19] Q. Zhang, J. Rong, D. Ma, B. Wei, The governing self-discharge processes in activated carbon fabric-based supercapacitors with different organic electrolytes, Energy Environ. Sci. 4 (6) (2011) 2152–2159, https://doi.org/10.1039/ c0ee00773k.

- [20] M. Xia, J. Nie, Z. Zhang, X. Lu, Z.L. Wang, Suppressing self-discharge of supercapacitors via electrorheological effect of liquid crystals, Nano Energy 47 (2018) 43–50, https://doi.org/10.1016/j.nanoen.2018.02.022.

- [21] H. Wang, Q. Zhou, B. Yao, H. Ma, M. Zhang, C. Li, G. Shi, Suppressing the selfdischarge of supercapacitors by modifying separators with an ionic polyelectrolyte, Adv. Mater. Interfaces 5 (10) (2018), https://doi.org/10.1002/admi.201701547.

- [22] L. Chen, H. Bai, Z. Huang, L. Li, Mechanism investigation and suppression of selfdischarge in active electrolyte enhanced supercapacitors, Energy Environ. Sci. 7 (5) (2014) 1750–1759, https://doi.org/10.1039/c4ee00002a.

- [23] L. Ye, L. Lou, Q. Guo, J. Xiong, H. Shi, L. Yang, Y. Wang, X. Liu, G. Xiang, Alleviating self-discharge of printed interdigital supercapacitor based on conjugatedly configured pairs of pre-sodiated manganese oxide, Chem. Eng. J. 504 (2025), https://doi.org/10.1016/j.cej.2024.158996.

- [24] X. Yan, S. Jing, T. Li, Y. Xiong, T. Hu, Z. Wang, X. Ge, Conjugately configured supercapacitors: Mitigating self-discharge based on pairs of pre-lithiated niobium oxides, Chem. Eng. J. 450 (2022), https://doi.org/10.1016/j.cej.2022.137977.

- [25] X. Yan, Y. He, X. Liu, S. Jing, J. Guan, W. Gao, S. Ray, Y. Xiong, T. Li, X. Ge, Deterministic effect of the solid-state diffusion energy barrier for a charge carrier on the self-discharge of supercapacitors, ACS Energy Lett. 8 (5) (2023) 2376–2384, https://doi.org/10.1021/acsenergylett.3c00453.

- [26] S. Jing, X. Yan, Y. Xiong, T. Li, J. Xiong, T. Hu, Z. Wang, L. Lou, X. Ge, Regulating the synergy coefficient of composite materials for alleviating self-discharge of supercapacitors, J. Energy Chem. 84 (2023) 34–40, https://doi.org/10.1016/j. jechem.2023.05.019.

- [27] L. Suo, O. Borodin, T. Gao, M. Olguin, J. Ho, X. Fan, C. Luo, C. Wang, K. Xu, “Water-in-salt” electrolyte enables high-voltage aqueous lithium-ion chemistries, Science 350 (6263) (2015) 938–943, https://doi.org/10.1126/science.aab1595.

- [28] K. Xu, Nonaqueous liquid electrolytes for lithium-based rechargeable batteries, Chem. Rev. 104 (10) (2004) 4303–4417, https://doi.org/10.1021/cr030203g.

- [29] J. Xie, D. Lin, H. Lei, S. Wu, J. Li, W. Mai, P. Wang, G. Hong, W. Zhang, Electrolyte and interphase engineering of aqueous batteries beyond “water-in-salt” strategy, Adv. Mater. 36 (17) (2024), https://doi.org/10.1002/adma.202306508.

- [30] K. Xu, C. Wang, Batteries: Widening voltage windows, Nat. Energy 1 (10) (2016) 1–2, https://doi.org/10.1038/nenergy.2016.161.

- [31] J. Zheng, G. Tan, P. Shan, T. Liu, J. Hu, Y. Feng, L. Yang, M. Zhang, Z. Chen, Y. Lin, J. Lu, J.C. Neuefeind, Y. Ren, K. Amine, L.-W. Wang, K. Xu, F. Pan, Understanding thermodynamic and kinetic contributions in expanding the stability window of aqueous electrolytes, Chem 4 (12) (2018) 2872–2882, https://doi.org/10.1016/j. chempr.2018.09.004.

- [32] Y. Zhu, S. Zheng, P. Lu, J. Ma, P. Das, F. Su, H.-M. Cheng, Z.-S. Wu, Kinetic regulation of MXene with water-in-LiCl electrolyte for high-voltage microsupercapacitors, Natl. Sci. Rev. 9 (7) (2022), https://doi.org/10.1093/nsr/ nwac024.

- [33] T. Liang, R. Hou, Q. Dou, H. Zhang, X. Yan, The applications of water-in-salt electrolytes in electrochemical energy storage devices, Adv. Funct. Mater. 31 (3) (2021), https://doi.org/10.1002/adfm.202006749.

- [34] Q. Dou, Y. Wang, A. Wang, M. Ye, R. Hou, Y. Lu, L. Su, S. Shi, H. Zhang, X. Yan, “water in salt/ionic liquid” electrolyte for 2.8 V aqueous lithium-ion capacitor, Sci. Bull. 65 (21) (2020) 1812–1822, https://doi.org/10.1016/j.scib.2020.07.009.

- [35] L. Chen, L. Cao, X. Ji, S. Hou, Q. Li, J. Chen, C. Yang, N. Eidson, C. Wang, Enabling safe aqueous lithium ion open batteries by suppressing oxygen reduction reaction, Nat. Commun. 11 (1) (2020), https://doi.org/10.1038/s41467-020-16460-w.

- [36] C. Yang, J. Chen, T. Qing, X. Fan, W. Sun, A. von Cresce, M.S. Ding, O. Borodin, J. Vatamanu, M.A. Schroeder, N. Eidson, C. Wang, K. Xu, 4.0 V Aqueous Li-Ion Batteries, Joule 1 (1) (2017) 122–132, https://doi.org/10.1016/j. joule.2017.08.009.

- [37] H. Li, J. Liang, Recent development of printed Micro-supercapacitors: Printable materials, printing technologies, and perspectives, Adv. Mater. 32 (3) (2020), https://doi.org/10.1002/adma.201805864.

- [38] J. Zhang, G. Zhang, T. Zhou, S. Sun, Recent developments of planar Microsupercapacitors: Fabrication, properties, and applications, Adv. Funct. Mater. 30 (19) (2020), https://doi.org/10.1002/adfm.201910000.

   - [40] H. Jiang, P.S. Lee, C. Li, 3D carbon based nanostructures for advanced supercapacitors, Energy Environ. Sci. 6 (1) (2013) 41–53, https://doi.org/ 10.1039/c2ee23284g.

   - [41] C. Wang, K. Xia, H. Wang, X. Liang, Z. Yin, Y. Zhang, Advanced carbon for flexible and wearable electronics, Adv. Mater. 31 (9) (2019), https://doi.org/10.1002/ adma.201801072.

   - [42] Y. Zhu, Q. Zhang, J. Ma, P. Das, L. Zhang, H. Liu, S. Wang, H. Li, Z.-S. Wu, Threedimensional (3D)-printed MXene high-voltage aqueous micro-supercapacitors with ultrahigh areal energy density and low-temperature tolerance, Carbon Energy 6 (8) (2024), https://doi.org/10.1002/cey2.481.

   - [43] P. Simon, Y. Gogotsi, Materials for electrochemical capacitors, Nat. Mater. 7 (11) (2008) 845–854, https://doi.org/10.1038/nmat2297.

   - [44] L. Yang, S. Cheng, J. Wang, X. Ji, Y. Jiang, M. Yao, P. Wu, M. Wang, J. Zhou, M. Liu, Investigation into the origin of high stability of δ-MnO2 pseudo-capacitive electrode using operando Raman spectroscopy, Nano Energy 30 (2016) 293–302, https://doi.org/10.1016/j.nanoen.2016.10.018.

   - [45] Z.Y. Leong, H.Y. Yang, A study of MnO2 with different crystalline forms for Pseudocapacitive desalination, ACS Appl. Mater. Interfaces 11 (14) (2019) 13176–13184, https://doi.org/10.1021/acsami.8b20880.

   - [46] A. Xia, W. Yu, J. Yi, G. Tan, H. Ren, C. Liu, Synthesis of porous δ-MnO2 nanosheets and their supercapacitor performance, J. Electroanal. Chem. 839 (2019) 25–31, https://doi.org/10.1016/j.jelechem.2019.02.059.

   - [47] X. Ge, C.D. Gu, X.L. Wang, J.P. Tu, Ionothermal synthesis of cobalt iron layered double hydroxides (LDHs) with expanded interlayer spacing as advanced electrochemical materials, J. Mater. Chem. A 2 (40) (2014) 17066–17076, https:// doi.org/10.1039/c4ta03789h.

   - [48] C.D. Gu, X. Ge, X.L. Wang, J.P. Tu, Cation-anion double hydrolysis derived layered single metal hydroxide superstructures for boosted supercapacitive energy storage, J. Mater. Chem. A 3 (27) (2015) 14228–14238, https://doi.org/10.1039/ c5ta03140k.

   - [49] X. Ge, C. Gu, Z. Yin, X. Wang, J. Tu, J. Li, Periodic stacking of 2D charged sheets: Self-assembled superlattice of Ni-Al layered double hydroxide (LDH) and reduced graphene oxide, Nano Energy 20 (2016) 185–193, https://doi.org/10.1016/j. nanoen.2015.12.020.

   - [50] A.M. Oickle, H.A. Andreas, Examination of water electrolysis and oxygen reduction as self-discharge mechanisms for carbon-based, aqueous electrolyte electrochemical capacitors, J. Phys. Chem. C 115 (10) (2011) 4283–4288, https:// doi.org/10.1021/jp1067439.

   - [51] B. Ganesh, D. Kalpana, N.G. Renganathan, Acrylamide based proton conducting polymer gel electrolyte for electric double layer capacitors, Ionics 14 (4) (2008) 339–343, https://doi.org/10.1007/s11581-008-0230-3.

   - [52] T. Tevi, H. Yaghoubi, J. Wang, A. Takshi, Application of poly (p-phenylene oxide) as blocking layer to reduce self-discharge in supercapacitors, J. Power Sources 241 (2013) 589–596, https://doi.org/10.1016/j.jpowsour.2013.04.150.

   - [53] H. Peng, L. Xiao, K. Sun, G. Ma, G. Wei, Z. Lei, Preparation of a cheap and environmentally friendly separator by coaxial electrospinning toward suppressing self-discharge of supercapacitors, J. Power Sources 435 (2019), https://doi.org/ 10.1016/j.jpowsour.2019.226800.

   - [54] L.-Q. Fan, Q.-M. Tu, C.-L. Geng, J.-L. Huang, Y. Gu, J.-M. Lin, Y.-F. Huang, J.H. Wu, High energy density and low self-discharge of a quasi-solid-state supercapacitor with carbon nanotubes incorporated redox-active ionic liquid-based gel polymer electrolyte, Electrochim. Acta 331 (2020), https://doi.org/10.1016/j. electacta.2019.135425.

   - [55] H. Huang, X. Chu, Y. Xie, B. Zhang, Z. Wang, Z. Duan, N. Chen, Z. Xu, H. Zhang, W. Yang, Ti3C2Tx MXene-based Micro-supercapacitors with ultrahigh volumetric energy density for all-in-one Si-electronics, ACS Nano 16 (3) (2022) 3776–3784, https://doi.org/10.1021/acsnano.1c08172.

   - [56] J. Cai, C. Lv, A. Watanabe, Laser direct writing of high-performance flexible allsolid-state carbon micro-supercapacitors for an on-chip self-powered photodetection system, Nano Energy 30 (2016) 790–800, https://doi.org/ 10.1016/j.nanoen.2016.09.017.

   - [57] C. Zhang, L. McKeon, M.P. Kremer, S.-H. Park, O. Ronan, A. Seral-Ascaso, S. Barwich, C.O. Coileain, N. McEvoy, H.C. Nerl, B. Anasori, J.N. Coleman, Y. Gogotsi, V. Nicolosi, Additive-free MXene inks and direct printing of microsupercapacitors, Nat. Commun. 10 (2019), https://doi.org/10.1038/s41467-01909398-1.

   - [58] N. Kurra, B. Ahmed, Y. Gogotsi, H.N. Alshareef, MXene-on-paper coplanar microsupercapacitors, Adv. Energy Mater. 6 (24) (2016), https://doi.org/10.1002/ aenm.201601372.

   - [59] Y. Liu, B. Zhang, Q. Xu, Y. Hou, S. Seyedin, S. Qin, G.G. Wallace, S. Beirne, J. M. Razal, J. Chen, Development of graphene oxide/polyaniline inks for high performance flexible microsupercapacitors via extrusion printing, Adv. Funct. Mater. 28 (21) (2018), https://doi.org/10.1002/adfm.201706592.

   - [60] G. Sun, J. An, C.K. Chua, H. Pang, J. Zhang, P. Chen, Layer-by-layer printing of laminated graphene-based interdigitated microelectrodes for flexible planar microsupercapacitors, Electrochem. Commun. 51 (2015) 33–36, https://doi.org/ 10.1016/j.elecom.2014.11.023.

   - [61] W. Yang, J. Yang, J.J. Byun, F.P. Moissinac, J. Xu, S.J. Haigh, M. Domingos, M. A. Bissett, R.A.W. Dryfe, S. Barg, 3D printing of freestanding MXene architectures

- [39] S. Iqbal, H. Khatoon, A.H. Pandit, S. Ahmad, Recent development of carbon based materials for energy storage devices, Mater. Sci. Energy Technol. 2 (3) (2019) 417–428, https://doi.org/10.1016/j.mset.2019.04.006.

10

<!-- Page 11 -->

_Journal of Energy Storage 129 (2025) 117380_

_L. Ye et al._

for current-collector-free supercapacitors, Adv. Mater. 31 (37) (2019), https://doi.

org/10.1002/adma.201902725.

- [62] H. Li, X. Li, J. Liang, Y. Chen, Hydrous RuO2-decorated MXene coordinating with silver nanowire inks enabling fully printed Micro-supercapacitors with extraordinary volumetric performance, Adv. Energy Mater. 9 (15) (2019), https:// doi.org/10.1002/aenm.201803987.

- [63] Y. Yue, N. Liu, Y. Ma, S. Wang, W. Liu, C. Luo, H. Zhang, F. Cheng, J. Rao, X. Hu, J. Su, Y. Gao, Highly self-healable 3D microsupercapacitor with MXene-graphene composite aerogel, ACS Nano 12 (5) (2018) 4224–4232, https://doi.org/10.1021/ acsnano.7b07528.

11
