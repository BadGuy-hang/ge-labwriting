# Micro-tabless-pouch-cell (MTPC) with high energy density and exposed functional current collector for flexible device

本地 PDF · [原件](inbox.pdf) · [DOI 10.1016/j.cej.2022.138913](https://doi.org/10.1016/j.cej.2022.138913) · [返回目录](../目录.md)

<!-- Page 1 -->

Chemical Engineering Journal 451 (2023) 138913

Contents lists available at ScienceDirect

# Chemical Engineering Journal

journal homepage: www.elsevier.com/locate/cej

## Micro-tabless-pouch-cell (MTPC) with high energy density and exposed functional current collector for flexible device

Yige Xiong, Xiaohui Yan, Taibai Li, Huixin Jin, Ziliang Chen, Xuejiao Xu, Xiang Ji, Xiang Ge<sup>*</sup>

_Department of Materials and Metallurgy, Guizhou University, Guiyang, Guizhou 550025, China_

|A R T I C L E I N F O|A B S T R A C T|
|---|---|
|_Keywords:_<br>Micro-tabless<br>Functional current collector<br>Light weight<br>Flexible integration<br>Li-ion batteries|Power sources with stable electrochemical performance, flexible integration, and function extensibility are<br>essential to meet the demands for emerging flexible electronics. The simultaneous realization of these properties<br>is challenging based on current solutions for designing flexible batteries. Herein, we develop a new type of design<br>strategy called Micro-tabless-pouch-cell (MTPC), which realizes the miniaturization of pouch cells by replacing<br>the conventional ultrasonic welding protocol with an innovative tab-glue-hot-welding process during sealing.<br>The electrochemical performance of the electrodes in the MTPC is comparable to that of the coin cell, while the<br>weight of the entire MTPC device is reduced by 95%, resulting in a 2230.93% increase in gravimetric energy<br>density (14.242 Wh/kg vs 0.611 Wh/kg). The miniaturization enables the MTPC to be easily integrated on<br>flexible substrates. Moreover, the MTPC has a unique structure of exposed current collector, which enables<br>function extensibility. As a proof of concept, an MTPC with smart self-protection capability upon over-heating is<br>demonstrated by integrating a reversible thermal switch composed of an Ecoflex/ethanol composite. The<br>simultaneous realization of robust electrochemical performance, capability for flexible integration, and function<br>extensibility in MTPC is expected to push the developments for various high-end flexible electronics that require<br>stable input of energy.|

## **1. Introduction**

Next-generation flexible devices such as skin electronics [1–3], internet of things [4], wearable healthcare devices [5–10], and biointegrated electronics [11–13] require customizable electrochemical energy storage devices which can adapt to the complicated working environment [14,15]. In these application scenarios, the energy modules are expected to not only provide stable electrochemical performance, but also have mechanical flexibility and designable functionality to allow for direct and natural integration with the electronics [16,17]. However, for electrochemical energy storage devices, the simultaneous realization of these properties is hindered by the difficult synergy among various components (electrodes [18–20], electrolytes [21–25], separators [26], and package materials) with different requirements [27–29].

Currently, various strategies have been reported to design and fabricate energy storage systems with targeted functions and potentials for integration with flexible devices [27,30,31], among which the most extensively studied approaches are based on packageless batteries or supercapacitors working with hydrogel electrolytes [32–38]. Because

such systems can work in ambient environments without packaging, allowing the miniaturization and patterned design of energy storage arrays with less challenge during fabrication and integration. Nevertheless, the narrow electrochemical window of water (1.23 V) in the aqueous system leads to low energy density, limiting their application in high-end flexible devices which require stable and long-term input of energy [39,40]. Alternatively, flexible Li-ion batteries (LIBs) working with nonaqueous electrolytes are promising candidates due to their high energy density, low self-discharge, and long durability [41–45]. The fabrication of non-aqueous flexible LIBs mainly relies on two design approaches, including developing intrinsically flexible materials, or engineering geometrically flexible devices based on rigid components [46–49]. For all-flexible-materials-based batteries, the intrinsic flexibility of the materials endows the whole device with desirable omnidirectional flexibility. But their electrochemical performance is usually limited by the type of active materials. Besides, the air impermeability of most flexible/stretchable package materials (rubbers, for example) cannot compete with metals used for coin cells or aluminum-plastic film used for pouch cells [50]. On the other hand, macroscopically flexible

* Corresponding author. _E-mail address:_ xge@gzu.edu.cn (X. Ge).

https://doi.org/10.1016/j.cej.2022.138913

> Received 24 March 2022; Received in revised form 8 August 2022; Accepted 26 August 2022 Available online 30 August 2022 1385-8947/© 2022 Elsevier B.V. All rights reserved.

<!-- Page 2 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al._

batteries exploiting segmented layouts would have better stability and stable electrochemical performance because the fabrication of each battery unit is not limited by flexible materials [51,52], thus are considered promising to serve in high-end flexible devices. In 2013, a flexible lithium-ion battery that exploits silicone elastomers as substrates and uses arrays of small-scale storage components with segmented layouts as well as deformable electrical interconnects was reported [53], representing a milestone work showing how elaborately designed energy storage components can be combined with the suitable patterned structure to serve in flexible devices. Despite the inspiring results, further extension has been hindered due to the high technological barrier during fabrication to develop such batteries with simultaneously stable performance and air impermeability. It’s highly desirable to develop arrays of miniaturized energy storage components for flexible devices based on easily available commercial materials and

industrially mature protocols.

Pouch cells are batteries enclosed by soft polymer aluminum-plastic films [54]. Compared with coin cells or cylindrical cells, the difference is the lack of rigid (usually steel materials) packaging. The thin aluminumplastic film provides the possibility for the enabling of flexible batteries. Several flexible pouch cells based on macroscopically engineered structures are reported, including spine-like [55], wavy [56], and accordion-like batteries [57]. However, constructing flexible batteries based on arrays of pouch cells has been barely reported, to our knowledge. The key challenge is the miniaturization of the pouch cell, which is limited by the conventional fabrication process that involves the ultrasonic welding of electrode tabs. The ultrasonic welding process would damage the electrodes with areas in the range of centimeter-scale (Fig. S1). While this is negligible in large pouch cell with battery core rolled from meter-scale long electrode, the fabrication of miniaturized

**Fig. 1.** Schematic illustration of the design principle for MTPCs achieved by replacing the conventional ultrasonic welding with a direct glue hot-sealing process. a) Schematic diagram highlights that MTPCs can serve as miniaturized units for being integrated into flexible devices, which are difficult to achieve in other cell configurations. b) Schematic photograph gives the fabrication process of the MTPG.

2

<!-- Page 3 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al._

pouch cell with electrode at the scale of centi-meter range or smaller is formidably difficult to achieve.

Herein, we report a new type of design strategy called micro-tablesspouch-cell (MTPC), which avoids the implementation of electrode tabs for providing electron pathways from the current collector to the external circuit. Instead, the current collector side of the electrode is directly adhered with the plastic pouch film with pre-punched holes, achieving a pouch cell with directly exposed pathway for electron transport. The ultrasonic welding protocol is thus avoided, enabling the miniaturization of the pouch cell component. We demonstrate the realization of one MTPC with high capacity (1.40 mAh at 1.0 mA, 200th cycle) while its size is only 22.0 * 22.0 * 0.78 mm<sup>3</sup> . Furthermore, the directly exposed current collector enables further targeted extension of functions. As a proof of concept, we show the integration of a soft and reversible thermal-cut-off gadget made of Ecoflex-ethanol composite on the exposed current collector to realize a self-protective pouch cell that can reversibly switch off/on during heating/cooling. The MTPC design is expected to meet the demand of next-generation flexible devices which require high energy density, stable output, and function extensibility.

## **2. Results and discussions**

### _2.1. Miniaturization of the pouch cell by avoiding ultrasonic welding_

To allow batteries for the direct and natural integration with flexible electronics, sufficiently thin geometrical forms are expected by virtue of bending-induced strain (typically to values less than 1 % to endow flexibility) decrease linearly with thickness at a given bending radius [53]. Commercialized LIBs are fabricated as coin cells [58,59], cylindrical cells [60], or pouch cells. The stainless-steel packaging in coin cells and cylindrical cells is rigid and heavy, thus limiting their deformation (Fig. 1 **a** ). Pouch cells have potential for flexible integration because the thickness of the packaging aluminum-plastic film is in the range of 200–300 μm. However, the miniaturization of pouch cells is challenging when downsized to scale less than 3.0 cm due to the tab welding step during fabrication. Conventionally, the ultrasonic welding process is used to join the electrode tab to the current collector, during which high-frequency ultrasonic acoustic vibrations are locally applied to create a solid-state welding, thus simultaneously leading to the damage and peeling off of the active materials layer on the electrode near the welded region (~1.5 cm diameter, inset in Fig. 1a and Fig. S1). Here we propose to achieve the miniaturization of the pouch cell by avoiding the ultrasonic welding process. Instead, the cathodes and anodes (Li3MnCoNiO6 (NCM) on Al and Li4Ti5O12 (LTO) on Cu) are assembled into aluminum-plastic film with pre-punched holes by using tab glue to realize air-tight sealing. The structures of the raw materials NCM and LTO were characterized by XRD (Fig. S2), SEM (Fig. S3), and TEM (Fig. S4). The assembly process of coated electrodes into MTPC is briefly shown in Fig. 1b. The NCM cathodes and LTO anodes were both punched into a disk shape with diameters of 12.7 mm (identical electrodes were assembled in coin cells for comparison). A 22.0 * 80.0 mm<sup>2</sup> aluminum-plastic film was folded in half and a hole with a diameter of 9.0 mm was punched, giving a film with a pair of holes after unfolding. To guarantee the air impermeability, a commercial ring-shaped white tab glue (composed of three layers enhanced sulfurized polymer resin material, characterized by SEM, FT-IR, and Raman, Figs. S5-S7) with an outer diameter of 12.7 mm and inner diameter of 9.0 mm was used to adhere the current collector side of the electrode and the CPP (casting polypropylene) side of the aluminum-plastic film at 120<sup>◦</sup> C (temperature is determined by the TG-DTG of the tab glue, Fig. S8) on a hot plate, while the cathode and anode were respectively aligned with the pair of holes on the aluminum-plastic film. Note that the tab glue (conventionally used to hot seal the electrode tab and the aluminum-plastic film in the traditional pouch cells fabrication process) was essential to closely adhere the metal/CPP interface. The thermal-welded interface in MTPC

is similar to that of the traditional pouch cell, which can effectively ensure the air tightness and the stability has been confirmed during practical applications (Fig. S9). Afterwards, a separator with a diameter of 16.0 mm was adhered to cover one side of the electrode (anode for example). The aluminum-plastic film was folded back along the original folding crease, aligning the cathode and anode. The two sides could then be hot sealed at 160<sup>◦</sup> C for 7 s with a sealing width of 1.2 mm. The device, with one side open, was then transferred to the dry room for electrolyte injection and vacuum sealing. After sealing, the redundant aluminum-plastic film can be cut, leaving a 22.0 * 22.0 * 0.78 mm<sup>3</sup> MTPC with its current collectors exposing to the environment as the electron pathway.

### _2.2. Electrochemical performance and flexible integration capability of_

_MTPC_

To investigate the exploitable electrochemical performance of the electrodes assembled in MTPC, we have fabricated and compared MTPCs and coin cells using pairs of identical electrodes (half-cell electrochemical performance are given in Figs. S10 and S11) with the same diameters of 12.7 mm. In the case of using electrodes with the similar active material loadings (13.0 ± 2.0 mg NCM, vs 12.0 ± 2.0 mg LTO), MTPC has obvious advantages in terms of weight, thinness and volume (Fig. 2 **a** ). MTPC is 95 % lighter than coin cells (0.23 g vs 5.07 g, Fig. S12), and its thickness is only 1/4 of coin cells (0.78 mm vs 3.28 mm, Fig. S12). MTPC is superior in terms of size while its electrochemical performance is comparable to coin cell. The areal capacity calculated based on the electrode (diameter of 12.7 mm) is 1.18 mAh/ cm<sup>2</sup> , and the areal capacity calculated based on the overall area of the MTPC (22.0 * 22.0 mm<sup>2</sup> ) is 0.31 mAh/cm<sup>2</sup> . Fig. 2b shows the charge/ discharge curves of the MTPC and the coin cell at the 5th cycle (0.1 mA, 1.5–3.0 V). The MTPC and the coin cell show comparable capacity and similar characteristics in the charge/discharge curve. The electrodes used in MTPC performed as well as those of coin cells. Therefore, the electrochemical performance of MTPC has been superior to that of flexible batteries based on soft materials. To study the stability of MTPC, cycling was performed at different currents (Fig. 2c). The MTPC provides an initial capacity of 1.51 mAh at 0.1 mA. After running for 25 cycles and adjusting the current to 1.0 mA, a capacitor of 1.39 mAh can be maintained. The MTPC shows excellent stability in the following cycles (1.40 mAh at 1.0 mA, 200th cycle; 1.31 mAh at 2.0 mA, 201th cycle; 1.23 mAh at 2.0 mA, 751th cycle). The gravimetric energy density of MTPC is 14.242 Wh/kg and the volumetric energy density is 8.704 Wh/L. Compared with coin cells using the same electrodes, the gravimetric energy density of MTPC was increased by 2230.93 % and the volumetric energy was increased by 188.9 % (Comparison of electrochemical performance between MTPC and coin cells, Table S1). The simultaneous realization of thinness, lightness and outstanding electrochemical performance endows MTPC to be a promising candidate to be integrated with flexible devices. As a proof of concept, we integrated four MTPCs on a flexible PDMS substrate and connected them in parallel with crumpled copper wires to power an LED. The device provides stable output in various harsh environments including as bending, twisting, stretching, etc. (Fig. 2d). Noteworthy, even if the entire system is submerged in deionized water and twisted, the MTPCs can work stably, verifying the robustness of the packaging approach (Movie S1).

### _2.3. Function extensibility for the current collector of MTPC_

In conventional batteries, current collectors provide mechanical support for the active materials and a path for electrons to travel to/from the external circuits [61–63]. They are essential, but often overlooked components of batteries. Herein, one unique feature of MTPC is the direct exposure of the current collector, which allows the design and integration of various functions. As a proof of concept, we demonstrate a smart thermal-switchable current collector which endows the reversible

3

<!-- Page 4 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al.  Chemical Engineering Journal 451 (2023) 138913_

**Fig. 2.** Demonstration of the outstanding electrochemical performance, robustness and the capability for flexible integration of the MTPC. a) Performance comparison of coin cell and MTPC in various aspects. b) Comparison of the charge/discharge curves between coin cell and MTPC assembled using two pairs of identical electrodes tested at the 5th cycle, respectively. c) Cycling stability of the MTPC. The left inset shows a red LED powered by the MTPC. The right inset shows the data in the first 50 cycles. d) Demonstration of a flexible device made of MTPC array integrated on PDMS substrate. The robust device can provide stable output under stretching, bending, twisting conditions, and can even work in deionized water.

self-protection of the MTPC upon thermal abuse. The fabrication process is briefly illustrated in Fig. 3 **a** . Briefly, we used 3D printing to manufacture a Poly Lactic Acid (PLA) template with rectangular groove and box-shaped protrusion (8.0 * 2.0 * 3.0 mm<sup>3</sup> ). The Ecoflex precursor in the liquid state was then poured into the template and cured to obtain arrays of Ecoflex containers (chamber size of 8.0 * 2.0 * 3.0 mm<sup>3</sup> ). Afterward, a layer of (~200 μm) half-cured Ecoflex was capped onto the Ecoflex container with slight pressure (0.50 kPa), forming a hollow Ecoflex monolith. A syringe was used to inject 20 μL of ethanol into the chamber of the Ecoflex. After pulling out the syringe, the half-cured Ecoflex can repair itself, during which additional half-cured Ecoflex can be used to guarantee the sealing. This Ecoflex/ethanol composite, upon heat stimuli, can work as a soft actuator combining high tolerable strain, reasonably high stress and low density [64,65]. Next, an elastic and conductive cantilever made of nickel/PDMS composite was

integrated onto the Ecoflex/ethanol composite. The whole composite was adhered to the multifunctional current collector. By bending one end of the cantilever downward to contact the current collector, a stress was generated between the current collector and the cantilever, providing a reliable electron pathway from the current collector to the external circuit at the initial state (Fig. 3b). The movement of the cantilever is triggered by the abnormal over-heating of the MTPC, thus cutting-off the conductive cantilever and realizes the self-protection of the MTPC. Once the battery is overheated ( _>_ 80<sup>◦</sup> C), the ethanol (with a boiling point of 78.3<sup>◦</sup> C) inside the Ecoflex vaporizes, pushing the thin Ecoflex cap upward, thus lifting the conductive cantilever and cutting off the connection between the MTPC and the external circuit. Alternatively, as the temperature drops, the ethanol liquefies. The elastic Ecoflex and nickel/PDMS composite can recover to its initial state as a whole, which again generates the connection between the external

4

<!-- Page 5 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al._

**Fig. 3.** The unique configuration of the MTPC with exposed current collector enables function extensibility. A thermally sensitive function is implemented here as a proof of concept. a) Schematic illustration of the fabrication process of the flexible and soft thermal switch. b) Schematic illustration showing the reversible switch ON and OFF upon heat stimuli.

circuit and the current collector (Movie S2). The reversible evaporation/ condensation of ethanol, as well as the high elasticity of the Ecoflex and the PDMS endow good reversibility for the smart heat protection function (Fig. S13).

To further demonstrate the working mechanism and practical application of the MTPC with smart thermal-switchable function. We first analyzed the strain/stress distribution during the heat-actuation process and the strain distribution of a single MTPC in the bending state based on finite element analysis (Fig. 4 **a, b** , and Fig. S14). The initial stress between the nickel/PDMS cantilever and the current collector indicates good connection during the on-state (Fig. 4b). When an expansion of the hollow chamber is implanted, the contact stress gradually decreases to zero, corresponding to the cut-off of the battery. The contact stress can be reversibly generated when the expanded chamber shrinks upon cooling. During the whole process, the maximum stress in the cantilever occurs at the heated state and in the position above the hollow chamber (Movie S3). Based on the above design ideas and simulation, a prototype MTPC with the reversible heat-self-protection function is demonstrated in Fig. 4c and Fig. 4d. To visualize the on/off state of the MTPC, an LED is connected to the external circuit as an indicator (Movie S4). The cut-off upon over-heating is shown by putting the MTPC in heated oil (with the detected temperature of 81.3<sup>◦</sup> C) and the recovery process is shown by transferring the MTPC to cooled water (detected temperature of 6.8<sup>◦</sup> C). The reversible on/off of the LED proves the successful integration for the self-protection function to the MTPC as well as its robust water-proof property. It’s expected other custom-made functions are feasible for the MTPC with function extensibility.

## **3. Conclusion**

In conclusion, we have designed and manufactured a new type of small pouch cell, referred to as Micro-tabless-pouch-cell (MTPC), to realize the miniaturization of pouch cells by avoiding the ultrasonic welding process used in the conventional protocol. The reliable sealing enabled by tab glue allows the electrodes to perform electrochemically at their full potential. The robustness and the capability to be integrated with flexible devices are demonstrated by integrating an array of MTPCs on PDMS substrates. During repeated stretching, bending, and twisting, the MTPC-LED system can work stably underwater. Furthermore, the unique structure of the exposed current collector enables the further extension of functionals. As a proof of concept, an Ecoflex-ethanol thermal actuator is integrated to endow reversible self-protection capability upon over-heating. Our research shows that MTPC has significant potential to be used in high-end flexible electronics where high electrochemical performance and function extensibility are necessary.

### **4. Material and methods**

### _4.1. Preparation of Electrodes for cell fabrication_

The electrodes were prepared by a conventional slurry coatingdrying process. The raw active materials, including NCM with the size of 8.0–12.0 μm or LTO with the size of 4.0–7.0 μm was provided by New Resources Technology, Singapore. The binder was prepared by dissolving PVDF powder (Canrd) into _N_ -Methyl-2-pyrrolidone (NMP, Canrd) to form a 5 % solution. For slurry preparation, the active material (NCM or LTO) is mixed with Super P with a mass ratio of 96:4. Then, the

5

<!-- Page 6 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al.  Chemical Engineering Journal 451 (2023) 138913_

**Fig. 4.** Demonstration of the thermal-responsive MTPC. a-b) Finite element analysis showing the working mechanism for the thermal-responsive switch at the heated state (a) or the cooled state (b). The on/off state can be visualized using the strain at the interface between the cantilever and the current collector. c-d) Demonstration of the thermal-responsive MTPC. It can smartly cut off when heated (c), and reversibly recover when cooled (d).

calculated volume of 5 % PVDF solution was added into the active material/conductor powders to form a slurry containing 4 % binder. The slurry was formed by planetary centrifugal mixing (SK-300SII, Kakuhunter) for three cycles (90 min total), and then coated with a four-sided stainless steel notch bar with a certain gap height on the Al (Cathode) or Cu (Anode) substrate. The coated electrodes were then dried in an oven at 60<sup>◦</sup> C for 12 h. Generally, the loading thickness of the cathode (excluding Al substrate) is 70.0 ± 8.0 μm. The thickness of the anode (excluding Cu substrate) is 90.0 ± 15.0 μm.

### _4.2. Characterization of the raw materials_

The phase and morphology of the active materials were characterized by XRD (PANalytical B. V. Empyrean), SEM (HITACHI SU8010), and TEM (FEI Tecnai G2 F20) respectively. The composition of the tab glue is analyzed using TG (NSK TG/DTA7300), and FT-IR (Thermo Fisher Scientific, Nicolet iS50), and Raman (HORIBA Scientific LabRAM HR Evolution), SEM (ΣIGMA + X-Max20, Carl Zeiss AG).

### _4.3. Fabrication of coin cell as the control group_

For comparison, CR2032 type coin cells are used. The electrodes were punched using a 12.7 mm φ disc punch (Ted PELLA, Inc) and weighted with a microbalance with the readability of 0.001 mg (MSA6.6S-000-DM, Sartorius). The electrodes were then assembled in an argon-filled glove box (Mikrouna Universal). For half cells, lithium metal was used as the counter and reference electrode. The electrolyte used contains 1.0 M LiPF6 in ethylene carbonate (EC)/dimethyl carbonate (DMC) (3:7 by vol.).

_4.4. Fabrication of micro-tabless-pouch-cell with exposed current collector_

The miniaturization of pouch cells using the conventional method is limited by the ultrasonic tab-welding process, which produces bonds between the metals on the electrode and the tab for fusing. This imposes high energy input in a centimeter-scale area where the active material layer would be damaged. Herein, we propose a tabless configuration for fabricating a micro pouch cell with the directly exposed current collector. To guarantee air-tight sealing, the 80.0 μm white tab glue (composed of three layers enhanced sulfurized polymer resin material) is used to attach the metallic current collector and the inner side of the aluminum-plastic film. For the cathode or anode with a diameter of 12.7 mm, the electrode is placed on a hot plate with the metal side of the electrode facing up. A ring-shaped white tab glue with an outer diameter of 12.7 mm and an inner diameter of 9.0 mm is gently aligned onto the electrode. After heating at about 120<sup>◦</sup> C for 30 s, the tab glue is softened and adhered to the metallic current collector. Afterward, a 22.0 mm * 80.0 mm aluminum-plastic film is folded in half, and then a punching die with a diameter of 9.0 mm is used to punch the folded aluminum-plastic film. After unfolding, a pair of holes are left on the aluminum-plastic film for attaching the cathode and anode, respectively. The aluminumplastic film is then placed on the hot plate, with its inner CPP side facing up and the outer Nylon side facing down. The hot plate is turned on to heat the aluminum-plastic film to 120<sup>◦</sup> C. The cathode attached with tab glue was then adhered to the aluminum-plastic film with its active material layer facing up and the center aligning to one of the punched holes in the aluminum-plastic film. A 100.0 g cylinder steel tool with a diameter of 12.7 mm is placed onto the electrode for 30 s to guarantee air-tight sealing at the interface between the cathode and the aluminumplastic film. Thereafter, the anode was also adhered to the other hole on the aluminum-plastic film. A separator with a diameter of 16.0 mm is

6

<!-- Page 7 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al._

covered onto the anode and fixed with polyimide tape. The aluminumplastic film is folded again along the original folding crease, aligning the cathode and the anode. The two sides of the aluminum-plastic film are then sealed with a hot press sealer (TP-701-B HEAT SEAL, TESTER SANGYO Co, ltd.) at 160<sup>◦</sup> C for 7 s with a sealing width of 1.2 mm on each side. The device now has three sealed sides (one folded side and two hot sealed sides) and one open side. The following steps are carried out in a dry room with a dew point of − 60<sup>◦</sup> C. The device is filled with 70 μL electrolyte with a pipette and then sealed inside a vacuum sealing machine (TOKICO, Japan), producing the MTPC with exposed current collector.

### _4.5. Electrochemical tests_

The rate and cycling tests were performed on LANHE CT3001A battery tester. The voltage windows of NCM-Li, LTO-Li, and NCM-LTO were 3.0 V to 4.3 V, 1.0 V to 3.0 V, and 0 to 2.7 V, respectively. For EIS, the cells were stabilized for 3 cycles and then charged to a given voltage and then rested for one day before being tested on an electrochemical workstation (CHI 660E).

### _4.6. Fabrication and integration of the smart thermal switch_

To demonstrate the extensibility of various functions enabled by the unique structure of the exposed current collector, a thermal switch was designed, fabricated, and integrated on the current collector of the anode (Cu). A PLA template with rectangular groove and 8.0 * 2.0 * 3.0 mm<sup>3</sup> box-shaped protrusion was fabricated using a 3D printer. Ecoflex rubber (Smooth-On 00–30) was poured into the template and aged for 12 h. The solidified Ecoflex was demolded, giving an Ecoflex container with 8.0 * 2.0 * 3.0 mm<sup>3</sup> volume. For endowing the function of thermal actuation, 20 μL ethanol was injected into the hollow space using a syringe. A half-cured (15 min after mixing the two liquid Ecoflex raw materials) Ecoflex layer (~200.0 μm) was obtained by pouring the mixed Ecoflex liquid onto an aluminum-film. Then this layer was capped onto the obtained Ecoflex container and aged for 12 h under slight pressure (0.50 kPa) at room temperature, forming a hollow Ecoflex monolith. To integrate switchable electron path, a cantilever made of nickel foam filled with PDMS was attached at the upper side of the Ecoflex. The whole system was then integrated onto the copper current collector of the MTPC with epoxy glue. The tail of the nickel was connected with a conductive wire using silver glue. The head of the nickel/ PDMS composite was bent downward to touch the copper current collector, generating a pre-stress to guarantee good contact. When being heated, the ethanol would evaporate, lifting the cantilever upward and cut-off the circuit, thus providing reversible self-protection of the cell against heat.

### _4.7. Finite element analysis (FEA)_

To analyze the strain and stress distribution of the thermal switch integrated on the exposed current collector, modeling was run using the static structural module in the ANSYS workbench software.

For the Ecoflex container, the dimension of the Ecoflex container is set as 25.00 * 10.00 * 6.25 mm<sup>3</sup> . The Young’s Modulus is about 0.083 MPa. For the sealed ethanol, using the dimension is set as 8.00 * 2.00 * 3.25 mm<sup>3</sup> . For the cantilever (made of nickel foam filled with PDMS) attached to the Ecoflex, the dimension is set as 33.25 * 3.00 * 9.25 mm<sup>3</sup> and Young’s Modulus is 100.00 MPa. For the current collector at the bottom, the dimension is set as 10.00 * 6.00 * 0.50 mm<sup>3</sup> .

To analyze how the evaporation of ethanol under heating actuated the device, a thermal expansion model was used. For the ethanol, a thermal expansion coefficient of 1/<sup>o</sup> C was used, while the thermal expansion of 0 was set for other materials. To simulate the actuating process, a temperature rise process from 0<sup>◦</sup> C to 0.6<sup>◦</sup> C was imposed, simulating a 60 % expansion of the sealed ethanol, which deformed the

Ecoflex container and pushed the cantilever upward, leading to the cutoff of the electron pathway. The strain and stress distribution in the cantilever provide theoretical guidance for the further improvement of the stability of the device. Besides, the switch state can be judged using the generated stress at the interface between the current collector and the cantilever.

### **Declaration of Competing Interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

### **Data availability**

Data will be made available on request.

### _Acknowledgements_

This work was supported by the Natural Science Foundation of Guizhou Science and Technology Department (QKHJC-ZK[2021]YB257), and the National Natural Science Foundation of China (52164036).

### _Author contributions_

Y.X. conceived and designed the experimental work and prepared the manuscript; H.Y. carried out the finite element analysis; T.L. purchased all the chemicals; H.J. helped with SEM characterizations; Z.C. helped with XRD tests; X.X. edited the figures; X.J. edited the manuscript. X.G. supervised the overall project. All authors have given approval to the final version of the manuscript.

### **Appendix A. Supplementary data**

Additional figures, discussions and movies are provided in the Supporting Information. Supplementary data to this article can be found online at https://doi.org/10.1016/j.cej.2022.138913.

## **References**

- [1] Y.R. Jeong, G. Lee, H. Park, J.S. Ha, Stretchable, Skin-Attachable Electronics with Integrated Energy Storage Devices for Biosignal Monitoring, Acc. Chem. Res. 52 (1) (2019) 91–99.

- [2] S. Wang, J. Xu, W. Wang, G.-J.-N. Wang, R. Rastak, F. Molina-Lopez, J.W. Chung, S. Niu, V.R. Feig, J. Lopez, Skin electronics from scalable fabrication of an intrinsically stretchable transistor array, Nature 555 (2018) 83.

- [3] J.Y. Oh, Z. Bao, Second Skin Enabled by Advanced Electronics, Adv. Sci. 6 (2019) 1900186.

- [4] J. Chang, J. Shang, Y. Sun, L.K. Ono, D. Wang, Z. Ma, Q. Huang, D. Chen, G. Liu, Y. Cui, Y. Qi, Z. Zheng, Flexible and stable high-energy lithium-sulfur full batteries with only 100% oversized lithium, Nat. Commun. 9 (2018) 4480.

- [5] Y. Liu, M. Pharr, G.A. Salvatore, Lab-on-Skin: A Review of Flexible and Stretchable Electronics for Wearable Health Monitoring, ACS Nano 11 (2017) 9614–9635.

- [6] J. He, C. Lu, H. Jiang, F. Han, X. Shi, J. Wu, L. Wang, T. Chen, J. Wang, Y.e. Zhang, H. Yang, G. Zhang, X. Sun, B. Wang, P. Chen, Y. Wang, Y. Xia, H. Peng, Scalable production of high-performing woven lithium-ion fibre batteries, Nature 597 (7874) (2021) 57–63.

- [7] Y. Gao, H. Hu, J. Chang, Q. Huang, Q. Zhuang, P. Li, Z. Zheng, Realizing HighEnergy and Stable Wire-Type Batteries with Flexible Lithium-Metal Composite Yarns, Adv. Energy Mater. 11 (2021) 2101809.

- [8] Z. Lou, L. Li, L. Wang, G. Shen, Recent Progress of Self-Powered Sensing Systems for Wearable Electronics, Small 13 (2017) 1701791.

- [9] B. Wang, A. Thukral, Z. Xie, L. Liu, X. Zhang, W. Huang, X. Yu, C. Yu, T.J. Marks, A. Facchetti, Flexible and stretchable metal oxide nanofiber networks for multimodal and monolithically integrated wearable electronics, Nat. Commun. 11 (2020) 2405.

- [10] Y. Yan, X. Liu, J. Yan, C. Guan, J. Wang, Electrospun Nanofibers for New Generation Flexible Energy Storage, Energy Environ. Mater. 4 (4) (2021) 502–521.

- [11] T.R. Ray, J. Choi, A.J. Bandodkar, S. Krishnan, P. Gutruf, L. Tian, R. Ghaffari, J. A. Rogers, Bio-Integrated Wearable Systems: A Comprehensive Review, Chem. Rev. 119 (8) (2019) 5461–5533.

7

<!-- Page 8 -->

_Chemical Engineering Journal 451 (2023) 138913_

_Y. Xiong et al._

- [12] S. Chen, L. Sun, X. Zhou, Y. Guo, J. Song, S. Qian, Z. Liu, Q. Guan, E. Meade Jeffries, W. Liu, Y. Wang, C. He, Z. You, Mechanically and biologically skin-like elastomers for bio-integrated electronics, Nat. Commun. 11 (2020) 1107.

- [13] S. Choi, H. Lee, R. Ghaffari, T. Hyeon, D.-H. Kim, Recent Advances in Flexible and Stretchable Bio-Electronic Devices Integrated with Nanomaterials, Adv. Mater. 28 (22) (2016) 4203–4218.

- [14] Z. Lv, W. Li, L.e. Yang, X.J. Loh, X. Chen, Custom-Made Electrochemical Energy Storage Devices, ACS Energy Lett. 4 (2) (2019) 606–614.

- [15] Y. Liang, C.-Z. Zhao, H. Yuan, Y. Chen, W. Zhang, J.-Q. Huang, D. Yu, Y. Liu, M.M. Titirici, Y.-L. Chueh, H. Yu, Q. Zhang, A review of rechargeable batteries for portable electronic devices, InfoMat 1 (1) (2019) 6–32.

- [16] A.o. Chen, X. Guo, S. Yang, G. Liang, Q. Li, Z.e. Chen, Z. Huang, Q.i. Yang, C. Han, C. Zhi, Human joint-inspired structural design for a bendable/foldable/ stretchable/twistable battery: achieving multiple deformabilities, Energy Environ. Sci. 14 (6) (2021) 3599–3608.

- [17] S. Mukherjee, A. Albertengo, T. Djenizian, Beyond flexible-Li-ion battery systems for soft electronics, Energy Stor. Mater. 42 (2021) 773–785.

- [18] H. Wang, J. Fu, C. Wang, R. Zhang, Y. Li, Y. Yang, H. Li, Q. Sun, H. Li, Foldable high-strength electrode enabled by nanosheet subunits for advanced sodium-ion batteries, InfoMat 4 (2022) e12241.

- [19] P. Forouzandeh, P. Ganguly, R. Dahiya, S.C. Pillai, Supercapacitor electrode fabrication through chemical and physical routes, J. Power Sources 519 (2022), 230744.

- [20] S. Kim, H. Jung, W.-G. Lim, E. Lim, C. Jo, K.-S. Lee, J.W. Han, J. Lee, A Versatile Strategy for Achieving Fast-Charging Batteries via Interfacial Engineering: Pseudocapacitive Potassium Storage without Nanostructuring, Small 18 (2022) 2202798.

- [21] J. Shi, L. Ding, Y. Wan, L. Mi, L. Chen, D. Yang, Y. Hu, W. Chen, Achieving longcycling sodium-ion full cells in ether-based electrolyte with vinylene carbonate additive, J. Energy Chem. 57 (2021) 650–655.

- [22] H.-J. Liang, Z.-Y. Gu, X.-X. Zhao, J.-Z. Guo, J.-L. Yang, W.-H. Li, B. Li, Z.-M. Liu, W.L. Li, X.-L. Wu, Ether-Based Electrolyte Chemistry Towards High-Voltage and LongLife Na-Ion Full Batteries, Angew. Chem. Int. Ed. 60 (51) (2021) 26837–26846.

- [23] X. Li, S. Zeng, W. Li, H. Lin, H. Zhong, H. Zhu, Y. Mai, Stretchable hydrogel electrolyte films based on moisture Self-absorption for flexible Quasi-solid-state batteries, Chem. Eng. J. 439 (2022), 135741.

- [24] C. Liu, J. Wang, W. Kou, Z. Yang, P. Zhai, Y. Liu, W. Wu, J. Wang, A flexible, ionconducting solid electrolyte with vertically bicontinuous transfer channels toward high performance all-solid-state lithium batteries, Chem. Eng. J. 404 (2021), 126517.

- [25] V. Kumaravel, J. Bartlett, S.C. Pillai, Solid Electrolytes for High-Temperature Stable Batteries and Supercapacitors, Adv. Energy Mater. 11 (2021) 2002869.

- [26] J. Jeong, J. Lee, J. Kim, J. Chun, DongGyu Kang, S.M. Han, C. Jo, J. Lee, A biopolymer-based functional separator for stable Li metal batteries with an additive-free commercial electrolyte, J. Mater. Chem. A 9 (12) (2021) 7774–7781.

- [27] D. Chen, Z. Lou, K. Jiang, G. Shen, Device Configurations and Future Prospects of Flexible/Stretchable Lithium-Ion Batteries, Adv. Funct. Mater. 28 (2018) 1805596.

- [28] Y.-Y. Wang, B.-H. Hou, J.-Z. Guo, Q.-L. Ning, W.-L. Pang, J. Wang, C.-L. Lü, X.L. Wu, An Ultralong Lifespan and Low-Temperature Workable Sodium-Ion Full Battery for Stationary Energy Storage, Adv. Energy Mater. 8 (2018) 1703252.

- [29] B. Peng, Z. Sun, L. Zhao, J. Li, G. Zhang, Dual-Manipulation on P2Na0.67Ni0.33Mn0.67O2 Layered Cathode toward Sodium-Ion Full Cell with Record Operating Voltage Beyond 3.5 V, Energy Stor, Mater. 35 (2021) 620–629.

- [30] J. Chang, Q. Huang, Y. Gao, Z. Zheng, Pathways of Developing High-EnergyDensity Flexible Lithium Batteries, Adv. Mater. 33 (2021) 2004419.

- [31] S. Zhang, Y. Liu, J. Hao, G.G. Wallace, S. Beirne, J. Chen, 3D-Printed Wearable Electrochemical Energy Devices, Adv. Funct. Mater. 32 (3) (2022) 2103092.

- [32] H. Huang, L. Han, X. Fu, Y. Wang, Z. Yang, L. Pan, M. Xu, A Powder Self-Healable Hydrogel Electrolyte for Flexible Hybrid Supercapacitors with High Energy Density and Sustainability, Small 17 (2021) 2006807.

- [33] S. Zheng, H. Wang, P. Das, Y. Zhang, Y. Cao, J. Ma, S.F. Liu, Z.S. Wu, Multitasking MXene Inks Enable High-Performance Printable Microelectrochemical Energy Storage Devices for All-Flexible Self-Powered Integrated Systems, Adv. Mater. 33 (2021) 2005449.

- [34] C. Gao, J. Huang, Y. Xiao, G. Zhang, C. Dai, Z. Li, Y. Zhao, L. Jiang, L. Qu, A seamlessly integrated device of micro-supercapacitor and wireless charging with ultrahigh energy density and capacitance, Nat. Commun. 12 (2021) 2647.

- [35] Z. Tian, X. Tong, G. Sheng, Y. Shao, L. Yu, V. Tung, J. Sun, R.B. Kaner, Z. Liu, Printable magnesium ion quasi-solid-state asymmetric supercapacitors for flexible solar-charging integrated units, Nat. Commun. 10 (2019) 4913.

- [36] X. Li, D. Lou, H. Wang, X. Sun, J. Li, Y.-N. Liu, Flexible Supercapacitor Based on Organohydrogel Electrolyte with Long-Term Anti-Freezing and Anti-Drying Property, Adv. Funct. Mater. 30 (2020) 2007291.

- [37] Q. Peng, J. Chen, T. Wang, X. Peng, J. Liu, X. Wang, J. Wang, H. Zeng, Recent advances in designing conductive hydrogels for flexible electronics, InfoMat 2 (5) (2020) 843–865.

- [38] X. Yan, S. Jing, T. Li, Y. Xiong, T. Hu, Z. Wang, X. Ge, Conjugately configured supercapacitors: Mitigating self-discharge based on pairs of pre-lithiated niobium oxides, Chem. Eng. J. 450 (2022), 137977.

- [39] Y. Shen, B. Liu, X. Liu, J. Liu, J. Ding, C. Zhong, W. Hu, Water-in-salt electrolyte for safe and high-energy aqueous battery, Energy Stor. Mater. 34 (2021) 461–474.

- [40] X. Tang, D. Zhou, B. Zhang, S. Wang, P. Li, H. Liu, X. Guo, P. Jaumaux, X. Gao, Y. Fu, C. Wang, C. Wang, G. Wang, A universal strategy towards high–energy aqueous multivalent–ion batteries, Nat. Commun. 12 (2021) 2857.

- [41] X. Cheng, J. Pan, Y. Zhao, M. Liao, H. Peng, Gel Polymer Electrolytes for Electrochemical Energy Storage, Adv. Energy Mater. 8 (2018) 1702184.

- [42] T. Ye, J. Wang, Y. Jiao, L. Li, E.r. He, L. Wang, Y. Li, Y. Yun, D. Li, J. Lu, H. Chen, Q. Li, F. Li, R. Gao, H. Peng, Y.e. Zhang, A Tissue-Like Soft All-Hydrogel Battery, Adv. Mater. 34 (4) (2022) 2105120.

- [43] C.-Y. Fan, D. Xie, X.-H. Zhang, W.-Y. Diao, R. Jiang, X.-L. Wu, Homogeneous Li+ Flux Distribution Enables Highly Stable and Temperature-Tolerant Lithium Anode, Adv. Funct. Mater. 31 (2021) 2102158.

- [44] F. Huang, T. Li, X. Yan, Y. Xiong, X. Zhang, S. Lu, N. An, W. Huang, Q. Guo, X. Ge, Ternary Deep Eutectic Solvent (DES) with a Regulated Rate-Determining Step for Efficient Recycling of Lithium Cobalt Oxide, ACS, Omega. 7 (13) (2022) 11452–11459.

- [45] T. Li, Y. Xiong, X. Yan, T. Hu, S. Jing, Z. Wang, X. Ge, Closed-loop cobalt recycling from spent lithium-ion batteries based on a deep eutectic solvent (DES) with easy solvent recovery, J. Energy Chem. 72 (2022) 532–538.

- [46] H. Li, Y. Ding, H. Ha, Y. Shi, L. Peng, X. Zhang, C.J. Ellison, G. Yu, An AllStretchable-Component Sodium-Ion Full Battery, Adv. Mater. 29 (2017) 1700898.

- [47] Z. Song, X. Wang, C. Lv, Y. An, M. Liang, T. Ma, D. He, Y.-J. Zheng, S.-Q. Huang, H. Yu, H. Jiang, Kirigami-based stretchable lithium-ion batteries, Sci. Rep. 5 (2015) 10988.

- [48] Y. Zhao, J. Guo, Development of flexible Li-ion batteries for flexible electronics, InfoMat 2 (5) (2020) 866–878.

- [49] J. Xia, X. Zhang, Y. Yang, X. Wang, J. Yao, Electrospinning fabrication of flexible, foldable, and twistable Sb2S3/TiO2/C nanofiber anode for lithium ion batteries, Chem. Eng. J. 413 (2021), 127400.

- [50] J. Chang, Q. Huang, Z. Zheng, A Figure of Merit for Flexible Batteries, Joule 4 (7) (2020) 1346–1349.

- [51] L. Yin, J.K. Seo, J. Kurniawan, R. Kumar, J. Lv, L. Xie, X. Liu, S. Xu, Y.S. Meng, J. Wang, Highly Stable Battery Pack via Insulated, Reinforced, Buckling-Enabled Interconnect Array, Small 14 (2018) 1800938.

- [52] X. Chen, L. Yin, J. Lv, A.J. Gross, M. Le, N.G. Gutierrez, Y. Li, I. Jeerapan, F. Giroud, A. Berezovska, R.K. O’Reilly, S. Xu, S. Cosnier, J. Wang, Stretchable and Flexible Buckypaper-Based Lactate Biofuel Cell for Wearable Electronics, Adv. Funct. Mater. 29 (2019) 1905785.

- [53] S. Xu, Y. Zhang, J. Cho, J. Lee, X. Huang, L. Jia, J.A. Fan, Y. Su, J. Su, H. Zhang, H. Cheng, B. Lu, C. Yu, C. Chuang, T.-I. Kim, T. Song, K. Shigeta, S. Kang, C. Dagdeviren, I. Petrov, P.V. Braun, Y. Huang, U. Paik, J.A. Rogers, Stretchable batteries with self-similar serpentine interconnects and integrated wireless recharging systems, Nat. Commun. 4 (2013) 1543.

- [54] W.J. Cao, J. Shih, J.P. Zheng, T. Doung, Development and characterization of Liion capacitor pouch cells, J. Power Sources 257 (2014) 388–393.

- [55] G. Qian, B. Zhu, X. Liao, H. Zhai, A. Srinivasan, N.J. Fritz, Q. Cheng, M. Ning, B. Qie, Y. Li, S. Yuan, J. Zhu, X. Chen, Y. Yang, Bioinspired, Spine-Like, Flexible, Rechargeable Lithium-Ion Batteries with High Energy Density, Adv. Mater. 30 (2018) 1704947.

- [56] W. Liu, J. Chen, Z. Chen, K. Liu, G. Zhou, Y. Sun, M.S. Song, Z. Bao, Y. Cui, Stretchable Lithium-Ion Batteries Enabled by Device-Scaled Wavy Structure and Elastic-Sticky Separator, Adv. Energy Mater. 7 (2017) 1701076.

- [57] C. Shi, T. Wang, X. Liao, B. Qie, P. Yang, M. Chen, X. Wang, A. Srinivasan, Q. Cheng, Q. Ye, A.C. Li, X. Chen, Y. Yang, Accordion-like stretchable Li-ion batteries with high energy density, Energy Stor. Mater. 17 (2019) 136–142.

- [58] S. Chen, C. Niu, H. Lee, Q. Li, L.u. Yu, W.u. Xu, J.-G. Zhang, E.J. Dufek, M. S. Whittingham, S. Meng, J. Xiao, J. Liu, Critical Parameters for Evaluating Coin Cells and Pouch Cells of Rechargeable Li-Metal Batteries, Joule 3 (4) (2019) 1094–1105.

- [59] X. Yan, T. Li, Y. Xiong, X. Ge, Synchronized ion and electron transfer in a blue T- Nb2O5-x with solid-solution-like process for fast and high volumetric charge storage, Energy Stor. Mater. 36 (2021) 213–221.

- [60] D.H. Jeon, S.M. Baek, Thermal modeling of cylindrical lithium ion battery during discharge cycle, Energy Convers. Manage. 52 (8-9) (2011) 2973–2981.

- [61] B. Evanko, S.J. Yoo, J. Lipton, S.-E. Chun, M. Moskovits, X. Ji, S.W. Boettcher, G. D. Stucky, Stackable bipolar pouch cells with corrosion-resistant current collectors enable high-power aqueous electrochemical energy storage, Energy Environ. Sci. 11 (10) (2018) 2865–2875.

- [62] P. Zhu, D. Gastol, J. Marshall, R. Sommerville, V. Goodship, E. Kendrick, A review of current collectors for lithium-ion batteries, J. Power Sources 485 (2021), 229321.

- [63] A. Fu, C. Wang, J. Peng, M. Su, F. Pei, J. Cui, X. Fang, J.-F. Li, N. Zheng, Lithiophilic and Antioxidative Copper Current Collectors for Highly Stable Lithium Metal Batteries, Adv. Funct. Mater. 31 (2021) 2009805.

- [64] A. Miriyev, K. Stack, H. Lipson, Soft material for soft actuators, Nat. Commun. 8 (2017) 596.

- [65] H. Wang, Y. Yao, X. Wang, L. Sheng, X.-H. Yang, Y. Cui, P. Zhang, W. Rao, R. Guo, S. Liang, W. Wu, J. Liu, Z.-Z. He, Large-Magnitude Transformable Liquid-Metal Composites, ACS Omega 4 (1) (2019) 2311–2319.

8
