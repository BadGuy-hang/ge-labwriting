# Strain Redistribution in Metal‐Sulfide‐Composite Anode for Enhancing Volumetric Lithium Storage

本地 PDF · [原件](inbox.pdf) · [DOI 10.1002/celc.201801254](https://doi.org/10.1002/celc.201801254) · [返回目录](../目录.md)

<!-- Page 1 -->

# **Accepted Article**

**Title:** Strain Redistribution in Metal-Sulfide-Composite Anode for Enhancing the Volumetric Lithium Storage

**Authors:** Dong Xie, Yingdong Yuan, Li Xiao, Faliang Cheng, Min Zhang, Hongbo Fan, and Xiang Ge

This manuscript has been accepted after peer review and appears as an Accepted Article online prior to editing, proofing, and formal publication of the final Version of Record (VoR). This work is currently citable by using the Digital Object Identifier (DOI) given below. The VoR will be published online in Early View as soon as possible and may be different to this Accepted Article as a result of editing. Readers should obtain the VoR from the journal website shown below when it is published to ensure accuracy of information. The authors are responsible for the content of this Accepted Article.

**To be cited as:** _ChemElectroChem_ 10.1002/celc.201801254

**Link to VoR:** http://dx.doi.org/10.1002/celc.201801254

**A Journal of**

**www.chemelectrochem.org**

<!-- Page 2 -->

10.1002/celc.201801254

ChemElectroChem

## **Strain Redistribution in Metal-Sulfide-Composite Anode for Enhancing the Volumetric Lithium Storage**

Dong Xie,<sup>[a]</sup> Yingdong Yuan,<sup>[a]</sup> Li Xiao,<sup>[a]</sup> Faliang Cheng<sup>,</sup> *,<sup>[a]</sup> Min Zhang,<sup>[a]</sup> Hongbo Fan,<sup>[a]</sup> and Xiang Ge<sup>,</sup> *<sup>[b]</sup>

[a] _Dr. D. Xie, Y. D. Yuan, L. Xiao, Prof. F. L. Cheng, M. Zhang, H.B. Fan._

_Guangdong Engineering and Technology Research Center for Advanced Nanomaterials, School of Environment_

_and Civil Engineering, Dongguan University of Technology, Dongguan 523808, People's Republic of China._

[b] Dr. X. Ge

_School of Materials Science and Engineering, Nanyang Technological University 50 Nanyang Avenue, 639798 Singapore_

E-mail addresses: chengfl@dgut.edu.cn (F. L. Cheng), gexiang@ntu.edu.sg (X. Ge)

## **Abstract**

Volumetric capacity, though being the most important metric for batteries, remains difficult to improve. This work demonstrates that the large volume expansion of active material can be buffered when they are loaded on a backbone with medium volume expansion during lithium insertion, thus achieving a high volumetric specific capacity with acceptable cycling stability. Specifically, we imbedded SnS inside a MoS2@C brochosome-like matrix. The composite delivers tremendously improved volumetric specific capacity due to the synergy between the high-capacity SnS with alloy-type lithium storage mechanism and the MoS2@C brochosome-like backbone with moderate lithium storage capability and stable structure. This composite delivers highly reversible capacity and excellent capacity retention (720 mAh cm<sup>-3</sup> after 200 cycles at 200 mA g<sup>-1</sup> ), and superior rate capacity of 465 mAh cm<sup>-3</sup> at 4 A g<sup>-1</sup> . Such structure, involving a porous, stable and active matrix and a high-capacity filler in the pores could be a general structural guidance for making electrode materials with high volumetric specific capacity.

1

This article is protected by copyright. All rights reserved.

<!-- Page 3 -->

10.1002/celc.201801254

ChemElectroChem

**Keywords:** Metal sulfide; Lithium battery; Volumetric capacity; Finite element analysis

## **1. Introduction**

Lithium-ion batteries have become the most prevailing choice for various applications including electric vehicles and portable electronics.<sup>[1-3]</sup> Volumetric specific capacity, namely the ability to store as much charge as possible in a certain space, is the key parameter for energy storage device when used in miniaturized electronics like on-skin devices.<sup>[4-6]</sup> However, the progress to improve the volumetric energy density of Li-ion batteries are relatively slow considering numerous publications in the field of LIBs. This situation is largely limited by the bottleneck of electrode materials, in particular, the large strain induced by lithiation.

Metal sulphides were proven to be industrially applicable in the 1<sup>st</sup> generation commercialized rechargeable lithium batteries,<sup>[7]</sup> for example the Li-MoS2 cell manufactured by Moli Energy in the 1970s.<sup>[8]</sup> Afterwards, the 2<sup>nd</sup> generation Li-ion batteries based on intercalation electrodes (LiCoO2-Graphite) developed in 1991 by Sony became the mainstream for better safety to replace the 1<sup>st</sup> generation Li-MoS2 cells which contains metalic lithium electrode. However, the volumetric specific capacity of cells based on such intercalation-type materials are limited by large amounts of necessary host materials (Figure 1). Recently, numerous progress have been made to solve the safety issue of metallic lithium,<sup>[9, 10]</sup> indicating a great potential to make batteries with higher volumetric capacity like 1<sup>st</sup> generation cells but with better safety. In this case, developing metal sulphides with high volumetric specific capacity would have practical significance.<sup>[11]</sup>

Layered MoS2 is composed of three stacked atom layers (S-Mo-S) held together by weak van der Waals forces. Previously, we have confirmed that even if MoS2 experiences conversion type reaction, when the MoS2 is properly made into 2D sheets with thickness smaller than 10 nm and uniformly coated with carbon, it could show high stability.<sup>[12-14]</sup> However, unlike macro-scale 2D materials (considering floor tile) which can easily form tessellation in an “edge-to-edge”

2

This article is protected by copyright. All rights reserved.

<!-- Page 4 -->

10.1002/celc.201801254

ChemElectroChem

arrangement, nano-scale sheets like MoS2/C would have strong “edge-to-face” driving force and form various loosely packed secondary structure with high porosity.<sup>[15, 16]</sup> In this case, materials with nanosheet morphology has very low volumetric specific capacity even if they might show decent gravimetric specific capacity.<sup>[17-19]</sup> Therefore, the practical application of these type of materials needs further improvement of volumetric specific capacity by fully making use of the porous volume to host lithium, while not introducing extra strain during lithiation.

In this work, we first used finite element analysis (FEA) to study how lithiation strain could be tremendously buffered when the active material with larger volume expansion is discretely anchored on a backbone with smaller volume expansion. Under this concept, we fabricated a SnSMoS2@C composite with bio-inspired brocosome structure, within which we filled the pores of the MoS2@C backbone with a rationally selected SnS phase. The SnS phase is not only highly conductive (0.193-0.0083 S·cm<sup>-1</sup> )<sup>[20, 21]</sup> , but also provides a high theoretical capacity (356 mAh g<sup>-</sup> 1 plus 780 mAh g-1 for SnS to Sn/Li2S and Sn further lithiated to Li4.4Sn, respectively). Meanwhile, for the SnS material, the brochosome -like MoS2@C matrix can be considered as a robust backbone, with which the SnS could function with high reversibility. The above mechanisms result in a great synergy between the two materials. This result provides a general paradigm, namely loading high-capacity alloy-type material into a stable conversion-type porous matrix with moderate-capacity, to design material structures with high volumetric specific capacity while the lithiation strain is redistributed.

## **2. Experimental Section**

#### **2.1 Synthesis of MoS2@C-SnS composite**

First, the MoS2@C nanosheets were synthesized as following: 0.15 g PEG-20000, 0.6 g

3

This article is protected by copyright. All rights reserved.

<!-- Page 5 -->

10.1002/celc.201801254

ChemElectroChem

Na2MoO4·2H2O and 0.8 g CH3CSNH2 were dissolved and stirred for 30 min in 60 mL deionized water forming clear solution and then the mixture was transferred into a 100 mL Teflon-lined stainless steel autoclave. After annealed at 200 °C for 24 h, the precipitate was collected by centrifugation, washed with deionized water for three times, and freezing-dried. Second, the MoS2@C-SnS composite was synthesized by a hydrothermal route. 0.2 g MoS2@C nanosheets were dispersed into 60 mL deionized water with ultrasonic to form a homogeneous solution with addition of 0.45 g SnCl2·2H2O and 0.4 g thiourea. Then the solution was transferred to 100 mL Teflon-lined stainless steel autoclave and heated at 180 °C for 24 h. The resulting MoS2@C-SnS precipitate was collected by centrifugation, washed with deionized water and freezing-dried.

#### **2.2 Materials characterization**

Scanning electron microscopy (SEM, a Hitachi S4800) and transmission electron microscopy (TEM, JEOL-2100F) were implied for exploring the morphology and microstructure. X-ray diffraction (XRD, Rigaku D/Max-2550pc) using Cu _Kα_ radiation was employed to characterize the crystalline phase. X-ray photoelectron spectroscopy (XPS, ESCALAB_250Xi) using Al Kα X- ray as the excitation source was used for analyzing the compositions and chemical state of MoS2@C-SnS composite. The thermogravimetric (TG) curves are obtained by Netzsch STA 449C thermal analyzer. The element ratios analysis of MoS2@C-SnS composite was measured by inductively couped plasma-atomic emission spectroscopy (ICP-AES, JY2000-2). N2 adsorption was measured by using AUTOSORB-IQ2-MP gas sorption analyzer. The Brunauer-Emmett-Teller (BET) method was applied to calculate the specific areas, and the pore size distributions was derived from the adsorption section of the isotherms based on Barret-Joyner-Halanda (BJH) model.

The tap density was measured with cylinder (about 0.84 g cm<sup>-3</sup> for MoS2@C-SnS and 0.23 g cm<sup>-</sup> 3 for MoS2@C composite).

4

This article is protected by copyright. All rights reserved.

<!-- Page 6 -->

10.1002/celc.201801254

ChemElectroChem

#### **2.3 Electrochemical measurement**

The corresponding lithium storage performances of the as-prepared products were tested by using Coin-type test cell (CR2032). The working electrodes were prepared by mixing 80 wt. % resulting product, 10 wt. % carbon black and 10 wt. % polyvinylidene fluoride (PVDF) in N- methyl-2-pyrrolidone to form a slurry. The resultant slurry was casted on Ni foil current collectors with a diatermeter of about 1 cm and dried at 120 °C for 12 h in a vacuum oven. The electrolyte solution was 1 M LiPF6 dissolved in a mixture of ethylene carbonate (EC)-dimethyl carbonate (DMC) (1: 1 in volume ratio). The Li foil was used as the counter electrode and the CR2032-type coin cells were assembled in a high-purity Ar-filled glove box with a polypropylene (PP) microporous film (Cellgard 2300) as the separator. The cycling and rate performances were performed on LAND battery test system in a voltage range between 3.0 and 0.01 V ( _vs._ Li/Li<sup>+</sup> ) at 25 °C. Cyclic voltammetry (CV) curves were measured with a CHI 600E electrochemistry workstation from 3.0 V to 0.01 V ( _vs._ Li/Li<sup>+</sup> ) at 0.2 mV s<sup>-1</sup> .

#### **2.4 Finite element analysis**

To simulate the strain distribution and the strain rate during upon lithium diffusion, we used the AnSYS workbench FEA package, the coupled Transient-Thermal and Static-Structural modules. The fracture initiation was simulated using the cohesive zone method (CZM).<sup>[22]</sup> Detailed parameters are described in the Supporting Information.

## **3. Results and discussion**

### **3.1 Finite element analysis**

5

This article is protected by copyright. All rights reserved.

<!-- Page 7 -->

10.1002/celc.201801254

ChemElectroChem

**Figure 1:** (a) the geometric model for the simulation of lithiation induced volume expansion process; (b) shows the distribution of lithium concentration at the normalized lithiation progress of 5 %; (c) gives the calculated strain distribution in the deformed material at the normalized lithiation progress of 5 %.

Anode with high capacity usually experiences large volume change during lithiation.<sup>[23, 24]</sup> Because the surface layer (including the SEI and the binder layer) is not active and can not keep compliance with the active material, the repeated expansion/shrinkage is the main reason for performance decay. Herein, we propose to buffer this difference of strain by using a composite structure, where the material with high volume expansion is discretely anchored on a backbone with smaller volume expansion during lithiation. Figure 1a shows the geometric model for FEA simulation (detailed parameters are given in the supporting information). The rate of volume

6

This article is protected by copyright. All rights reserved.

<!-- Page 8 -->

10.1002/celc.201801254

ChemElectroChem

expansion during lithiation is defiend as αV (the subscript V indicates it’s volumetric expansion not linear expansion):

<!-- Start of picture text -->
𝛂𝑽 =  𝟏<br>𝐕 (𝛛𝐂 𝛛𝐕 𝑳𝒊 )<br>𝒑<br><!-- End of picture text -->

V is the volume of the material. CLi is the normalized lithium concentration, where 0 and 1 denote the complete delithiation and lithiation state, respectively. The substript p indicates the pressure is held constant. In the model shown in Figure 1a, the αV of the material with high volume expansion is 200 %. They are uniformly dispersed on a backbone with αV of 30 %. The whole active material is bonded to a surface SEI/binder layer with αV of 0. For the lithiation process, a cube representing the conductive additive is placed on one of the corner. The interface between this cube and the backbone material represents the lithiation front. For comparison, in the geometry of material without the buffering layer, the material with αV of 200 % is directly bonded to the SEI/binder layer.

In the geometry shown in Figure 1a, to simulate the distribution of lithium concentration, the thermal conduction module is used because the thermal conduction and lithium diffusion are mathematically identical (diffusion law).<sup>[25]</sup> A set of parameters including density, thermal conduction coefficient and heat capacity are defined (details in supporting information). In our case, it would take about 10 seconds for the lithium to diffusion across the whole material (see Movie S1 for the lithiation process). The lithiation progress is considered to be 100 % at 10 seconds. Figure 1b shows the distribution of lithium concentration at lithiation progress at 5 % (time step at 0.5 s). In both material with and without the buffering layer, the material at the lithiation front is fully lithiated. The maximum lithium concentration at the position near the binder layer is about 40 %. The difference in lithium concentration would cause the non-uniform expansion of the material. Figure 1c shows the strain distribution of the deformed material. Without buffering, the

7

This article is protected by copyright. All rights reserved.

<!-- Page 9 -->

10.1002/celc.201801254

ChemElectroChem

material would show very large strain (> 20%) localized at the binder layer. For the strain buffered composite, the strain localized at the interface between the material with αV = 30% and the material with αV = 200% is about 5 %. Besides, the strain the binder layer is smaller than 3 %.

**Figure 2:** Calculated strain distribution in the binder layer at different (number on the upper-left corner in each graph) normalized lithiation progress. Note that for alloy-type anode, the binder layer fractured when the lithiation progress is 5.9 %

For alloy-type anode, the large volume expansion would cause the fracture of the surface SEI and binder layer. In order to study this process, we used a cohesive zone method (CZM) for modelling.<sup>[22]</sup> The binder layer is sliced in the center, and the contact region is defined as CZM region. Therefore, the bonding in this region would show linear elastic loading followed by linear softening. The maximum normal/tangential contact stress is given (detailed parameters are given in the supporting information) so that the fracture occurs when the strain in the binder layer reaches

8

This article is protected by copyright. All rights reserved.

<!-- Page 10 -->

10.1002/celc.201801254

ChemElectroChem

~ 20%. Under this condition, we monitor the strain evolution upon the lithiation progress from 0

to 10 % (See movie S2).As shown in Figure 2, without the buffer layer, the large volume expansion

of the active material would cause significant strain (> 50% in the corner) even when the lithiation

progress (not lithium concentration) is only 1 %. When the lithiation progress reaches 5.9 %, the fracture occurs and immediately grow across the binder layer. On the contrary, if the active material

is loaded on the backbone of material with smaller expansion rate, the strain is redistributed and the binder layer would be safe. At lithiation progress of 10%, the strain near the fixed edge is 30 %.

In most areas, the strain is less than 5 %. These results indicate that using material with smaller volume expansion (like conversion-type material) to buffer discretely dispersed alloy-type material would be the key role for providing large volumetric specific capacity.

### **3.2 Material design and synthesis**

<!-- Start of picture text -->
(a)<br>200 nm<br>(b)<br>hydrothermal SnCl2·2H2O<br>hydrothermal<br>Na2MoO4·2H2O<br>CH3CSNH2<br>PEG-20000 MoS2@C SnS<br><!-- End of picture text -->

9

This article is protected by copyright. All rights reserved.

<!-- Page 11 -->

10.1002/celc.201801254

ChemElectroChem

**Figure 3:** (a) Structure of brochosome (a natural secreta found on leafhoppers), SEM picture collected from reference.<sup>[26]</sup> (b) Schematic illustration of the formation of MoS2@C-SnS composite.

Fundamentally, the storage of each lithium ion requires a hosting lattice which would occupy

a large amount of space. For materials based on conversion or alloying mechanism, higher volumetric specific capacity is potentially available. As a trade-off, larger amounts of movable lithium ions means higher structural change. Natural brochosomes, secreted by leafhoppers, are granules with nanoscale pores arranging in a honeycomb manner on their surfaces (Figure 3a).<sup>[27]</sup> The intricately structured particle would have uniform pores and integrated structure. Inspired by this, we propose a brochosome-like carbon coated MoS2 matrix (MoS2@C) would have both reliable mechanical property while assuring electron/ion transfer. If a high-capacity SnS phase can be uniformly loaded in the pore, this structure should be able to make full use of the space to store lithium while remain a good stability. To fabricate the above proposed materials, we first synthesize the brochosome-like MoS2@C matrix (Figure 3b). The MoS2@C nanosheets were synthesized at 200 °C. Under the hydrothermal condition, the 2D building blocks would selfassemble and form a porous brochosome-like assembly. Afterwards, the precipitates were purified and re-dispersed into deionized water with ultrasonic assistance to form a homogeneous solution. Finally, by adding SnCl2·2H2O and thiourea into the above solution for the second hydrothermal reaction at 200 °C, the SnS imbedded into MoS2@C brochosome-like matrix was realized to form MoS2@C-SnS composite.

10

This article is protected by copyright. All rights reserved.

<!-- Page 12 -->

10.1002/celc.201801254

ChemElectroChem

### **3.3 Material characterizations**

<!-- Start of picture text -->
(a)<br>C layer<br>200 nm 20 nm<br>(b)<br>50 nm<br>200 nm 5 nm<br><!-- End of picture text -->

**Figure 4:** The tapping density measurement and the electron microscope images of (a) MoS2@C and (b) MoS2@C-SnS

The decoration of SnS on in the pores of the MoS2@C backbone wouldn’t occupy extra space, which has huge advantage in terms of tapping density. As shown in Figure 4, the tapping density of MoS2@C-SnS is about 0.84 mg cm<sup>-3</sup> , more than 3.6 times higher than that of MoS2@C (~ 0.23 mg cm<sup>-3</sup> ). The morphology and structure of brochosome-like MoS2@C and MoS2@C-SnS composite are characterized by SEM and TEM.  As shown in Figure 4a, each MoS2@C nanosheet building block has a narrow size distribution of 50-100 nm, providing favorable driving force for the nanosheets to further assemble into a brocosome-like structure. Besides, using PEG-20000 as carbon source, the MoS2 nanosheets are wrapped by a thin carbon layer forming core-shell sheet

11

This article is protected by copyright. All rights reserved.

<!-- Page 13 -->

10.1002/celc.201801254

ChemElectroChem

structure, which is confirmed by HRTEM images (the inset of Figure 4a). The surface of the above synthesized MoS2@C provides favorable sites for the uniform loading of SnS. As shown in Figure 4b. The MoS2@C surface is densely covered by SnS nanoparticles in a very homogeneous way

where no SnS aggregation was observed. The size of each primary SnS particle is about 5 nm. The distribution of each phase can be investigated by measuring the lattice fringes to identify the phase in the HRTEM image. It’s clear that each imbedded SnS particle is anchored on the the MoS2@C substrate without aggregation. The element mapping of the energy dispersive X-ray (EDX) analysis are investigated, as shown in Figure S1. The Mo, Sn and C elements are uniformly distributed over the whole area of MoS2@C-SnS composite. Additionally, the nitrogen sorption isotherm of MoS2@C-SnS composite is shown in Figure S2, and the specific surface area form the BET method is about 41.5 m<sup>2</sup> g<sup>-1</sup> . The pore-size distribution obtained from BJH method is shown in the inset of Figure S2, and the dominant peaks are in the range of 10-30 nm, which is consistent with SEM analysis. We expect this structure would simultaneously achieve high volumetric specific capacity and stability<sup>[28, 29]</sup> . Furthermore, the thin carbon layer homogenously coated on the curved MoS2 nanosheets can further improve their electronic conductivity and effectively suppress dissolution of polysulfides<sup>[12, 14]</sup> . Therefore, such novel structured MoS2@C-SnS composite are expected to have enhanced electrochemical performances for LIBs.

12

This article is protected by copyright. All rights reserved.

<!-- Page 14 -->

10.1002/celc.201801254

ChemElectroChem

<!-- Start of picture text -->
(a) (b) XPS survey<br>MoS2@C-SnS<br>MoS2@C<br>SnS<br>10 20 30 40 50 60 70 80 1000 800 600 400 200 0<br>2  Binding energy (eV)<br>(c) (d)<br>Sn 3d5/2<br>Mo 3d5/2 Sn 3d3/2<br>Mo 3d3/2<br>S 2s<br>226 228 230 232 234 480 485 490 495 500<br>Binding energy (eV) Binding energy (eV)<br>Intensity (a.u.)<br>Intensity (a.u.)<br>Sn 3d5/2<br>Sn 3d3/2<br>Sn 3p3/2 O 1s<br> O KLL Sn 3p1/2<br>Intensity(a.u) Mo 3p C 1s Mo 3d S 2p Sn 4d<br>Intensity (a.u.)<br><!-- End of picture text -->

**Figure 5** : (a) XRD patterns of SnS, MoS2@C and MoS2@C-SnS composite; (b) XPS survey spectrum of MoS2@C-SnS composite and high-resolution XPS spectra of Mo 3d (c) and Sn 3d (d). The X-ray diffraction (XRD) patterns of pristine SnS, MoS2@C and MoS2@C-SnS composite are used to analyze the phase composite, as shown in Figure 5a. For pristine SnS, the sharp diffraction peaks can be indexed to orthorhombic phase of SnS (JCPDS, No.39-0354). For MoS2@C composite, all the diffraction peaks can be matched with hexagonal MoS2 phase (JCPDS No. 17-1492), and the diffraction peaks of carbon layer cannot be observed due to the low content of amorphous carbon<sup>[12, 30, 31]</sup> . After second hydrothermal treatment, the main diffraction peaks located at 13.4°, 33.0°, 39.7°and 58.5° can be indexed to the (002), (100), (103) and (110) planes

of hexagonal MoS2 phase (JCPDS No. 17-1492), while the other diffraction peaks are related to orthorhombic phase of SnS, indicating that the SnS nanoparticles are growth on the surface of MoS2@C nanosheets. As shown in Figure 2b, the survey scan spectrum of MoS2@C-SnS shows the existence of Mo, Sn, S and C elements. In the Figure 2c, two peaks located at about 229.2 eV and 232.3 eV are observed, which are assigned to Mo5/2 and Mo3/2, respectively<sup>[31, 32]</sup> . These values are in accord with the XPS data in the literatures and assigned to Mo<sup>4+</sup> species in the MoS2<sup>[13, 33]</sup> . In addition, the peak at about 226.4 eV is attributed to S 2s<sup>[14, 34]</sup> . As shown in Figure 2d, two

13

This article is protected by copyright. All rights reserved.

<!-- Page 15 -->

10.1002/celc.201801254

ChemElectroChem

peaks of Sn 3d3/2 and Sn 3d5/2 are noticed at about 495.9 eV and 486.7 eV, respectively, corresponding to Sn<sup>2+[35]</sup> , further implying existence of SnS. Moreover, the ICP-AES results detected that the molar ratio of Mo: Sn was about 1:1 in the MoS2@C-SnS composite. Therefore, based on the analysis of TG curves in the Figure S3 and ICP-AES, the MoS2, SnS and carbon coating in MoS2@C-SnS composite were calculated to be about 48.6 wt.%, 46.0 wt.% and 5.4

wt.%, respectively.

### **3.4 Electrochemical performances**

<!-- Start of picture text -->
(a) 0.8 (b) 3.0<br>1.94 V 2.32 V   1st<br>2.5   2nd<br>0.4   3rd<br>2.0<br>0.0<br>1.5<br>-0.4 1st<br>1.82 V 2nd 1.0<br>-0.8 1.25 V 3rd 0.5<br>-1.2<br>0.0<br>0 300 600 900 1200 1500<br>0.0 0.5 1.0 1.5 2.0 2.5 3.0<br>Potential(V vs Li+/Li) Volumetric capacity  ( mAh cm-3 )<br>(c) 1800 100 (d) 1800<br>1500 1500 M oS2@C-SnS<br>MoS2@C-SnS 80<br>1200 MoS2@C 1200 M oS2@C<br>900 SnS 60 900 SnS<br>600 0.2 A g-1 40 600<br>300 20 300<br>0 0 0<br>0 40 80 120 160 200 0 10 20 30 40 50 60<br>Cycle number Cycle number<br>(e) 800<br>700<br>600500 4 A  g -1<br>400<br>300<br>200<br>100<br>0<br>0 100 200 300 400<br>Cycle number<br>0.2 A g-1<br>0.5 A g-1 0.2 A g-1<br>1 A g-1<br>2 A g-1 4 A g-1<br>Coulombic efficiency/%<br>Current (mA)<br>(VolumetricCapacity mA h cm<br>-3)<br>-3 )<br>Volumetriccapacity mAh cm (<br>-3)<br>Volumetric capacity (mA h cm<br>+/Li)<br>Voltage/(V vs Li<br><!-- End of picture text -->

**Figure 6.** Electrochemical performances of MoS2@C-SnS composite for LIBs: (a) CV curves from 3.0 V to 0.01 V at 0.1 mV s<sup>−1</sup> ; (b) Discharge-charge voltage profiles at 0.2 A g<sup>−1</sup> ; (c) Cycling stability at 0.2 A g<sup>−1</sup> and (d) Rate capabilities of SnS, MoS2@C and MoS2@C-SnS electrodes; (e) Cycling stability of MoS2@CSnS electrodes at 4 A g<sup>−1</sup> .

14

This article is protected by copyright. All rights reserved.

<!-- Page 16 -->

10.1002/celc.201801254

ChemElectroChem

The Li-ion storage performances of MoS2@C-SnS composite were studied by cyclic voltammetry (CV) and galvanostatic charge-discharge testing.  Figure 6a shows the first three CV curves of MoS2@C-SnS composite with the scanning rate of 0.2 mV s<sup>-1</sup> . In the first cathodic scan, two reduction peaks are observed, the first peak at around 1.25-0.5 V is ascribed to the irreversible decomposition of SnS to Sn, MoS2 to Mo metal and Li2S as well the formation of a solid electrolyte interface (SEI) film, the second peak between 0.5 V and 0.01 V is known to arise from the formation of LixSn alloys<sup>[34, 36, 37]</sup> . For comparison, the first cathodic scan of MoS2@C composite are shown in Figure S4. Only one broad shoulder starting from about 1.2 V and one dominant reduction peak at 0.5 V are observed, corresponding to the decomposition of MoS2 to Mo metal and Li2S as well as the formation of a SEI film. During the anodic scan, three peaks located at about 0.75 V, 1.93V and 2.32 V are detected. The peak at about 0.7 V is correlated with the dealloying process of LixSn, the peak at about 1.93 V is attributed to recombination of Sn<sup>2+</sup> and S<sup>2-</sup> [38, 39], and the other peak located at about 2.32 V is indicative of the formation of sulfur or polysulfide (e.g. S8 and Li2S6) by oxidation of Li2S in accord with results (Figure S4) of MoS2@C electrode<sup>[14]</sup> . Interestingly, there are almost unchanged and remain steady for the CV curves after the initial cycle, suggesting high reversibility and stability for Li-ion storage. As shown in Figure 6b, the charge-discharge curves of the MoS2@C-SnS composite over a voltage range of 0.01-3.0 V were also investigated. In the initial discharge process, two defined plateaus at around 1.0 V and 0.25 V can be identified. In the charge process, three plateaus also can be detected around 0.6 V, 1.9 V and 2.3V, respectively. Therefore, all of the charge and discharge curves are in good agreement with the CV analysis.

The cycling stability of SnS, MoS2@C and MoS2@C-SnS electrodes are evaluated, and the results are shown in Figure 6c. The MoS2@C-SnS electrode delivers an initial discharge capacity

15

This article is protected by copyright. All rights reserved.

<!-- Page 17 -->

10.1002/celc.201801254

ChemElectroChem

of about 1126 mAh cm<sup>-3</sup> and a corresponding charge capacity of about 868 mAh cm<sup>-3</sup> with the coulombic efficiency of 77%. After the initial capacity loss, its specific capacity delivers only a slight decay with a high capacity of 720 mAh cm<sup>-3</sup> after 200 cycles at 200 mA g<sup>−1</sup> .  In contrast, the MoS2@C electrode can deliver an initial discharge capacity of about 288 mAh cm<sup>-3</sup> with a coulombic efficiency of 73.5% and it only maintains 112 mAh cm<sup>-3</sup> after 200 cycles; the first discharge capacity of about 571 mAh cm<sup>-3</sup> with a coulombic efficiency of 74.9% is observed for pure SnS electrode and serious capacity decay is observed during cycling (54 mAh cm<sup>-3</sup> after 100 cycles). Additionally, MoS2@C-SnS electrode exhibits superior rate capability compared to MoS2@C electrode, as shown in Figure 6d. At a high current density of 4 A g<sup>−1</sup> , the MoS2@C-SnS electrode has a capacity of about 465 mAh cm<sup>-3</sup> , whereas the capacities of merely 6 mAh cm<sup>-3</sup> and 47 mAh cm<sup>-3</sup> are delivered by pure SnS and MoS2@C electrodes. Furthermore, the long-term highrate performance of MoS2@C-SnS electrode was conducted (Figure 6e). And more notably, the capacity is almost stable and remains about 414 mAh cm<sup>-3</sup> after 400 cycles at 4 A g<sup>−1</sup> . All the above results demonstrate that the decoration of high-capacity SnS phase inside a MoS2@C backbone can dramatically enhances the volumetric capacity for lithium storage. The advantage of the structure includes the synergistic effect of alloying-type and the conversion-type metal sulfides, stable bio-inspired brocosome structure, facile electrolyte infusion and lithium diffusion pathway, and most importantly, the structural stability enabled by strain redistribution<sup>[34, 40]</sup> . We propose such materials design concept should be generally applicable for enhancing the volumetric capacity while maintaining the cycling stability.

## **3. Conclusions**

This work shows the combination of conversion-type and alloying-type sulphides in a suitable structure is a promising way for making electrode materials with high volumetric specific capacity.

16

This article is protected by copyright. All rights reserved.

<!-- Page 18 -->

10.1002/celc.201801254

ChemElectroChem

The MoS2@C nanosheets assembled into a brocosome-like structure serve as a robust backbone. The uniform loading of SnS in the pores would tremendously improve the volumetric specific capacity from 112 to 720 mAh cm<sup>-3</sup> when cycling at 200 mA g<sup>-1</sup> . It also has a superior rate capability of 465 mAh cm<sup>-3</sup> at 4 A g<sup>-1</sup> .  This result should provide a general guidance on designing materials with high volumetric capacity, namely integrating the alloying-type and the conversiontype materials in a bio-inspired brocosome structure, within which the two type of materials could mutually promote their volumetric specific capacity and cycle stability.

### **Acknowledgments**

This work was supported by National Natural Science Foundation of China (No. 21775022) and Guangdong Provincial Key Platform and Major Scientific Research Projects for Colleges and Universities (No. 2015KCXTD029, 2016KTSCX135, 2017KQNCX196).

## **References**

- [1] Z. Bai, Y. Zhang, Y. Zhang, C. Guo, B. Tang, _Chemistry–A European Journal_ **2015** , 21, 18187.

- [2] X. Ge, C. D. Gu, X. Wang, J. Tu, _J. Mater. Chem. A_ **2017** , 5, 8209.

- [3] Z. Ju, C. Guo, Y. Qian, B. Tang, S. Xiong, _Nanoscale_ **2014** , 6, 3268.

[4] D. Feng, T. Lei, M. R. Lukatskaya, J. Park, Z. Huang, M. Lee, L. Shaw, S. Chen, A. A. Yakovenko, A. Kulkarni, J. Xiao, K. Fredrickson, J. B. Tok, X. Zou, Y. Cui, Z. Bao, _Nature Energy_ **2018** , 3, 30.

[5] J. Han, D. Kong, W. Lv, D.-M. Tang, D. Han, C. Zhang, D. Liu, Z. Xiao, X. Zhang, J. Xiao, X. He, F.-C. Hsia, C. Zhang, Y. Tao, D. Golberg, F. Kang, L. Zhi, Q.-H. Yang, _Nat. Commun._ **2018** , 9, 402.

[6] X. Ge, C. Gu, Z. Yao, J. Sun, X. Wang, J. Tu, _Chem. Eng. J._ **2018** , 338, 211.

- [7] Y. Zhang, N. Wang, C. Sun, Z. Lu, P. Xue, B. Tang, Z. Bai, S. Dou, _Chem. Eng. J._ **2018** , 332, 370.

- [8] B. Scrosati, _J. Solid State Electrochem._ **2011** , 15, 1623.

- [9] L. Li, S. Basu, Y. Wang, Z. Chen, P. Hundekar, B. Wang, J. Shi, Y. Shi, S. Narayanan, N. Koratkar, _Science_ **2018** , 359, 1513.

- [10] K. Yan, Z. Lu, H.-W. Lee, F. Xiong, P.-C. Hsu, Y. Li, J. Zhao, S. Chu, Y. Cui, _Nature Energy_ **2016** , 1, 16010.

[11] Z. Zhu, Y. Tang, Z. Lv, J. Wei, Y. Zhang, R. Wang, W. Zhang, H. Xia, M. Ge, X. Chen, _Angew. Chem._ **2018** , 130, 3718.

[12] D. Xie, X. H. Xia, Y. D. Wang, D. H. Wang, Y. Zhong, W. J. Tang, X. L. Wang, J. P. Tu, _Chem. Eur. J._ **2016** , 22, 11617.

- [13] D. Xie, M. Zhang, F. L. Cheng, H. B. Fan, S. L. Xie, P. Liu, J. P. Tu, _Electrochim. Acta_ **2018** , 269, 632.

- [14] D. Xie, W. J. Tang, X. H. Xia, D. H. Wang, D. Zhou, F. Shi, X. L. Wang, C. D. Gu, J. P. Tu, _J. Power Sources_ **2015** , 296, 392.

17

This article is protected by copyright. All rights reserved.

<!-- Page 19 -->

10.1002/celc.201801254

ChemElectroChem

- [15] C. D. Gu, X. Ge, X. L. Wang, J. P. Tu, _J. Mater. Chem. A_ **2015** , 3, 14228.

- [16] X. Ge, C. Gu, Z. Yin, X. Wang, J. Tu, J. Li, _Nano Energy_ **2016** , 20, 185.

- [17] P. Xue, N. Wang, Y. Wang, Y. Zhang, Y. Liu, B. Tang, Z. Bai, S. Dou, _Carbon_ **2018** , 134, 222.

- [18] X. Chen, Y. Huang, X. Han, K. Zhang, _Electrochim. Acta_ **2018** , 284, 418.

- [19] X. Chen, Y. Huang, K. Zhang, X. Feng, M. Wang, _Electrochim. Acta_ **2018** , 259, 131.

- [20] J. Liu, M. Gu, L. Ouyang, H. Wang, L. Yang, M. Zhu, _ACS Appl. Mater. Interfaces_ **2016** , 8, 8502.

- [21] Y. Li, J. P. Tu, X. H. Huang, H. M. Wu, Y. F. Yuan, _Electrochem. Commun._ **2007** , 9, 49.

- [22] M. Elices, G. Guinea, J. Gomez, J. Planas, _Engineering fracture mechanics_ **2002** , 69, 137.

- [23] X. Chen, Y. Huang, K. Zhang, _J. Colloid Interface Sci._ **2018** , 513, 788.

- [24] X. Chen, Y. Huang, K. Zhang, W. Zhang, _J. Colloid Interface Sci._ **2017** , 506, 291.

- [25] S. Huang, F. Fan, J. Li, S. Zhang, T. Zhu, _Acta Mater._ **2013** , 61, 4354.

- [26] R. Rakitov, S. N. Gorb, _Journal of the Royal Society Interface_ **2013** , 10, 20130445.

- [27] S. Yang, N. Sun, B. B. Stogin, J. Wang, Y. Huang, T.-S. Wong, _Nat. Commun._ **2017** , 8, 1285.

- [28] F. Zheng, Q. Pan, C. Yang, X. Xiong, X. Ou, R. Hu, Y. Chen, M. Liu, _Chem. Eur. J_ **2017** , 23, 5051.

- [29] M.-H. Hsieh, G.-A. Li, W.-C. Chang, H.-Y. Tuan, _J. Mater. Chem. A_ **2017** , 5, 4114.

- [30] W. Tang, D. Xie, T. Shen, X. Wang, D. Wang, X. Zhang, X. Xia, J. Wu, J. Tu, _Chem. Eur. J_ **2017** , 23, 12924.

- [31] Z. Chen, D. Yin, M. Zhang, _Small_ **2018** , 14, e1703818.

- [32] D. Xie, X. H. Xia, W. J. Tang, Y. Zhong, Y. D. Wang, D. H. Wang, X. L. Wang, J. P. Tu, _J. Mater. Chem.A_ **2017** , 5, 7578.

- [33] G. Chen, S. P. Wang, R. Yi, L. F. Tan, H. B. Li, M. Zhou, L. T. Yan, Y. B. Jiang, S. Tan, D. H. Wang, S. G. Deng, X. W. Meng, H. M. Luo, _J. Mater. Chem. A_ **2016** , 4, 9653.

- [34] Y. Jiang, Y. Guo, W. Lu, Z. Feng, B. Xi, S. Kai, J. Zhang, J. Feng, S. Xiong, _ACS Appl. Mater. Interfaces_ **2017** , 9, 27697.

- [35] J. Li, X. Zhao, Z. Zhang, _J. Colloid Interface Sci._ **2017** , 498, 153.

- [36] J. Cai, Z. Li, P. K. Shen, _ACS Appl. Mater. Interfaces_ **2012** , 4, 4093.

- [37] B. Lu, J. Liu, R. Hu, H. Wang, J. Liu, M. Zhu, _Energy Storage Materials_ **2018** , 14, 118.

- [38] H. Ye, H. Li, F. Jiang, J. Yin, H. Zhu, _Electrochim. Acta_ **2018** , 266, 170.

- [39] H.-C. Tao, X.-L. Yang, L.-L. Zhang, S.-B. Ni, _J. Electroanal. Chem._ **2014** , 728, 134.

- [40] Y. Lou, D. He, Z. Wang, Y. Hu, Y. Shen, J. Ming, J. Chen, _Chemical Engineering Journal_ **2017** , 313, 1269.

18

This article is protected by copyright. All rights reserved.

<!-- Page 20 -->

10.1002/celc.201801254

ChemElectroChem

### **Table of Contexts:**

The proper combination of conversion-type and alloying-type sulphides in a suitable structure, within which the lithiation strain is alleviated, is a promising way for making electrode materials with high volumetric specific capacity. The large volume expansion of active material can be buffered when they are loaded on a backbone with medium volume expansion during lithium insertion, thus achieving a high volumetric specific capacity with acceptable cycling stability.

19

This article is protected by copyright. All rights reserved.
