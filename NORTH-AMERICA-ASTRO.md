# Rà soát Bắc Mỹ — Vật lý thiên văn và Vũ trụ học (`astro`)

Tài liệu tổng hợp tiến độ mở rộng **Space-Verse Atlas** sang khu vực Bắc Mỹ (`CAN`, `MEX`, `USA`) cho mảng **Vật lý thiên văn và Vũ trụ học (`astro`)**.

---

## 1. Tổng quan tiến độ

| Quốc gia | Mã ISO3 | Trạng thái | Quy mô hiện có | Tệp dữ liệu |
|---|---|---|---|---|
| **México** | `MEX` | **Hoàn thành (mở rộng sâu)** | 9 thành phố, 11 cơ quan, **175 người không trùng** (5 `full`, 6 `partial`) | `countries/MEX/*.txt`, `countries/MEX.json` |
| **Canada** | `CAN` | **Hoàn thành (mở rộng sâu)** | 19 thành phố, 28 cơ quan, **277 người không trùng** / 303 lượt (8 `full`, 20 `partial`) | `countries/CAN/*.txt`, `countries/CAN.json` |
| **Hoa Kỳ** | `USA` | **Hoàn thành Đợt 2 (toàn quốc)** | 90 thành phố, 112 cơ quan, **2.002 người không trùng** / 2.103 lượt (28 `full`, 84 `partial`) | `countries/USA/*.txt`, `countries/USA.json` |

---

## 2. Lưu ý dành cho sinh viên Việt Nam (Thực tập & Sau đại học)

- **Biên chế NASA & chương trình NSF REU (Hoa Kỳ):** Phần lớn vị trí biên chế liên bang tại NASA và các chương trình thực tập hè NSF REU chỉ nhận công dân hoặc thường trú nhân Hoa Kỳ. Sinh viên Việt Nam cần ưu tiên các chương trình mở rộng cho ứng viên quốc tế:
  - **Hoa Kỳ:** STScI Space Astronomy Summer Program (SASP), Caltech SURF & LIGO SURF, Carnegie Observatories Summer Student Program, Harvard-Smithsonian SAO (một số nhóm có quỹ riêng), hoặc bậc **PhD** tại các đại học nghiên cứu (hầu hết cấp học bổng toàn phần gồm học phí + sinh hoạt phí qua TA/RA/Fellowship).
  - **Canada:** Dunlap Institute / CITA / DAA SURP (University of Toronto), Perimeter Institute Undergraduate Student Program & học bổng Thạc sĩ PSI (tài trợ toàn phần), McGill TSI & UdeM iREx.
  - **México:** Học bổng sau đại học **CONAHCYT** cho chương trình Thạc sĩ / Tiến sĩ Vật lý thiên văn tại UNAM (IA, ICN, IRyA) và INAOE thường mở cho sinh viên quốc tế.

---

## 3. Danh mục tổng thể Hoa Kỳ (`USA`) — Kế hoạch Đợt 3 đến Đợt 8

### Đợt 3 — Trung tâm NASA, Đài quan sát Quốc gia, Viện Độc lập & Phòng thí nghiệm DOE

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu & Hạ tầng tiêu biểu | Trang chính thức |
|---|---|---|---|---|
| Greenbelt, MD | NASA Goddard Space Flight Center (GSFC) – Astrophysics Science Division | `institute` | Kính thiên văn không gian (JWST, HST, Roman, Fermi, Swift, NICER), vật lý thiên văn tia X/gamma, ngoại hành tinh, vũ trụ học | https://science.gsfc.nasa.gov/astrophysics/ |
| Pasadena, CA | NASA Jet Propulsion Laboratory (JPL) – Astronomy and Physics Directorate | `institute` | Thiết bị không gian hồng ngoại/sub-mm, quang học vành nhật hoa, ngoại hành tinh, vũ trụ học (SPHEREx, Euclid, Roman CGI) | https://www.jpl.nasa.gov/astronomy-and-physics |
| Mountain View, CA | NASA Ames Research Center – Astrophysics Branch | `institute` | Ngoại hành tinh (Kepler/TESS), hóa học thiên văn hồng ngoại (JWST/SOFIA), hình thành sao và hành tinh | https://www.nasa.gov/ames/astrophysics/ |
| Huntsville, AL | NASA Marshall Space Flight Center (MSFC) – Astrophysics Branch | `institute` | Thiên văn tia X (Chandra, IXPE), tia gamma (Fermi GBM), sóng hấp dẫn, vật lý Mặt Trời | https://www3.msfc.nasa.gov/astrophysics/ |
| Baltimore, MD | Space Telescope Science Institute (STScI) | `institute` | Trung tâm vận hành khoa học cho HST, JWST và Nancy Grace Roman Space Telescope | https://www.stsci.edu/ |
| Cambridge, MA | Center for Astrophysics \| Harvard & Smithsonian (CfA) | `institute` | Hợp tác HCO & SAO; thiên văn vô tuyến/sub-mm (SMA, EHT), tia X (Chandra), lý thuyết và ngoại hành tinh | https://www.cfa.harvard.edu/ |
| Tucson, AZ & Hilo, HI | NSF NOIRLab | `institute` | Trung tâm quốc gia Mỹ về thiên văn quang–hồng ngoại mặt đất (Kitt Peak, Gemini, CTIO, Vera C. Rubin Observatory) | https://noirlab.edu/ |
| Charlottesville, VA & Socorro, NM | National Radio Astronomy Observatory (NRAO) | `institute` | Vận hành VLA, VLBA, ngVLA và điều phối ALMA Bắc Mỹ | https://public.nrao.edu/ |
| Green Bank, WV | Green Bank Observatory (GBO) | `institute` | Kính thiên văn vô tuyến đơn hướng lớn nhất thế giới (GBT 100m), pulsar (NANOGrav), hóa học liên sao | https://greenbankobservatory.org/ |
| Boulder, CO & Maui, HI | National Solar Observatory (NSO) | `institute` | Vật lý Mặt Trời, kính thiên văn Mặt Trời Daniel K. Inouye (DKIST) và mạng lưới GONG | https://nso.edu/ |
| New York, NY | Flatiron Institute – Center for Computational Astrophysics (CCA) | `institute` | Vật lý thiên văn tính toán, động lực học thiên hà, lỗ đen, sao, vũ trụ học dữ liệu lớn | https://www.simonsfoundation.org/flatiron/center-for-computational-astrophysics/ |
| Pasadena, CA | Carnegie Science – Carnegie Observatories | `institute` | Tiến hóa thiên hà, siêu tân tinh, hằng số Hubble, vận hành Las Campanas & đối tác GMT | https://obs.carnegiescience.edu/ |
| Washington, DC | Carnegie Science – Earth and Planets Laboratory (EPL) | `institute` | Hình thành hành tinh, ngoại hành tinh, vật lý thiên văn hạt và nguồn gốc hệ Mặt Trời | https://epl.carnegiescience.edu/ |
| Princeton, NJ | Institute for Advanced Study (IAS) – School of Natural Sciences | `institute` | Vật lý thiên văn lý thuyết, vũ trụ học, lỗ đen, động lực học sao và hấp dẫn | https://www.ias.edu/sns |
| Flagstaff, AZ | Lowell Observatory | `institute` | Khoa học hành tinh, sao lùn và ngoại hành tinh, vận hành Lowell Discovery Telescope | https://www.lowell.edu/ |
| Mountain View, CA | SETI Institute | `institute` | Sinh học vũ trụ, tìm kiếm tín hiệu trí tuệ ngoài Trái Đất, ngoại hành tinh và khoa học hành tinh | https://www.seti.org/ |
| New York, NY | American Museum of Natural History (AMNH) – Dept. of Astrophysics | `institute` | Hình thành sao, sao lùn nâu, ngoại hành tinh, quang học thích ứng và môi trường liên sao | https://www.amnh.org/research/astrophysics |
| Batavia, IL | Fermilab – Cosmic Physics Center / Particle Astrophysics | `institute` | Vũ trụ học thực nghiệm (DES, DESI, CMB-S4, SPT), vật chất tối và neutrino thiên văn | https://www.fnal.gov/ |
| Berkeley, CA | Lawrence Berkeley National Laboratory (LBNL) – Physics / Cosmology | `institute` | Năng lượng tối, khảo sát quang phổ quy mô lớn (DESI, Supernova Cosmology Project), CMB | https://www.physics.lbl.gov/ |
| Menlo Park, CA | SLAC National Accelerator Laboratory – KIPAC | `institute` | Vũ trụ học và vật lý thiên văn hạt (Vera C. Rubin/LSST camera, Fermi LAT, X-ray, vật chất tối) | https://kipac.stanford.edu/ |
| Los Alamos, NM | Los Alamos National Laboratory (LANL) – Center for Theoretical Astrophysics | `institute` | Siêu tân tinh, sáp nhập sao neutron (kilonova), tia gamma, bức xạ thủy động lực học | https://cta.lanl.gov/ |
| Lemont, IL | Argonne National Laboratory (ANL) – Cosmological Physics & Advanced Computing | `institute` | Mô phỏng vũ trụ học siêu máy tính, năng lượng tối (LSST DESC, CMB-S4) | https://cpac.hep.anl.gov/ |
| Upton, NY | Brookhaven National Laboratory (BNL) – Cosmology & Astrophysics Group | `institute` | Cảm biến CCD cho Vera C. Rubin/LSST, bản đồ hydro 21cm (BMX, LuSEE-Night), năng lượng tối | https://www.bnl.gov/physics/ |
| Livermore, CA | Lawrence Livermore National Laboratory (LLNL) – Space Science | `institute` | Quang học tia X, vũ trụ học thấu kính hấp dẫn (LSST), vật lý hành tinh | https://space-science.llnl.gov/ |

---

### Đợt 4 — Các Đại học Vùng Đông Bắc & Mid-Atlantic

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu chính | Trang chính thức |
|---|---|---|---|---|
| Cambridge, MA | Harvard University – Department of Astronomy | `university` | Vật lý thiên văn quan sát và lý thuyết, hố đen (BHI), ngoại hành tinh, vũ trụ học | https://astronomy.fas.harvard.edu |
| Cambridge, MA | MIT – Kavli Institute for Astrophysics and Space Research (MKI) | `university` | Sóng hấp dẫn (LIGO), ngoại hành tinh (TESS), thiên văn tia X, vũ trụ học | https://www.space.mit.edu |
| Boston, MA | Boston University – Department of Astronomy | `university` | Vật lý không gian và từ quyển, thiên văn sao, hình thành sao, vùng liên sao | https://www.bu.edu/astronomy/ |
| Amherst, MA | UMass Amherst – Department of Astronomy | `university` | Thiên văn milimet (đối tác LMT), tiến hóa thiên hà, ngoại hành tinh, vũ trụ học | https://www.astro.umass.edu/ |
| New Haven, CT | Yale University – Department of Astronomy (YCAA) | `university` | Tiến hóa thiên hà, lỗ đen, ngoại hành tinh, vũ trụ học quan sát | https://astronomy.yale.edu |
| Providence, RI | Brown University – Department of Physics (Astrophysics & Cosmology) | `university` | Vũ trụ học lý thuyết và thực nghiệm, vật chất tối, cấu trúc quy mô lớn | https://physics.brown.edu/ |
| Hanover, NH | Dartmouth College – Department of Physics and Astronomy | `university` | Tiến hóa thiên hà, lỗ đen siêu khối lượng, vật lý không gian và vũ trụ học | https://physics.dartmouth.edu/ |
| New York, NY | Columbia University – Department of Astronomy & Astrophysics | `university` | Vật lý thiên văn lý thuyết, năng lượng cao, sao đặc, ngoại hành tinh, vũ trụ học | https://www.astro.columbia.edu |
| New York, NY | New York University (NYU) – Center for Cosmology and Particle Physics (CCPP) | `university` | Vũ trụ học lý thuyết và thống kê, vật chất tối, hấp dẫn, tiến hóa thiên hà | https://cosmo.nyu.edu/ |
| Ithaca, NY | Cornell University – Department of Astronomy (CCAPS) | `university` | Pulsar, thiên văn vô tuyến/sub-mm (CCAT), ngoại hành tinh, khoa học hành tinh | https://astro.cornell.edu |
| Stony Brook, NY | Stony Brook University – Department of Physics and Astronomy | `university` | Siêu tân tinh nhiệt hạch, vật lý thiên văn hạt nhân, vũ trụ học CMB/21cm | https://www.stonybrook.edu/commcms/physics-astronomy/astronomy/ |
| Rochester, NY | University of Rochester – Department of Physics and Astronomy | `university` | Động lực học sao và đĩa, ngoại hành tinh, thiết bị hồng ngoại, vũ trụ học | https://www.pas.rochester.edu/ |
| Rochester, NY | Rochester Institute of Technology (RIT) – CCRG | `university` | Tương đối tính số, sáp nhập lỗ đen và sao neutron, sóng hấp dẫn (LIGO/LISA) | https://www.rit.edu/ccrg |
| Syracuse, NY | Syracuse University – Center for Gravitational Wave Astronomy and Astrophysics | `university` | Thiên văn sóng hấp dẫn (LIGO/Cosmic Explorer), lỗ đen và sao đặc | https://gravitationalwaves.syracuse.edu/ |
| Princeton, NJ | Princeton University – Department of Astrophysical Sciences | `university` | Vũ trụ học lý thuyết/quan sát (ACT, PFS, Roman), ngoại hành tinh, từ thủy động lực học | https://web.astro.princeton.edu |
| Piscataway, NJ | Rutgers University – Astrophysics Group (Dept. of Physics & Astronomy) | `university` | Tiến hóa thiên hà, cụm thiên hà, thấu kính hấp dẫn, siêu tân tinh | https://physics.rutgers.edu/ |
| State College, PA | Penn State University – Department of Astronomy and Astrophysics | `university` | Ngoại hành tinh, thiên văn tia X, vật lý thiên văn đa thông tin (IceCube/AMON) | https://science.psu.edu/astro |
| Philadelphia, PA | University of Pennsylvania (UPenn) – Dept. of Physics & Astronomy | `university` | Vũ trụ học quan sát (DES, Simons Observatory, LSST), năng lượng tối, ngoại hành tinh | https://www.physics.upenn.edu/ |
| Pittsburgh, PA | Carnegie Mellon University (CMU) – McWilliams Center for Cosmology & Astrophysics | `university` | Mô phỏng vũ trụ học, học máy trong thiên văn, thấu kính hấp dẫn, LSST/DESI | https://www.cmu.edu/astro-cosmology/ |
| Pittsburgh, PA | University of Pittsburgh – PITT PACC | `university` | Khảo sát bầu trời lớn (LSST, DESI), thiên hà và vũ trụ học thống kê | https://www.pittpacc.pitt.edu/ |
| Baltimore, MD | Johns Hopkins University – Department of Physics and Astronomy | `university` | Vũ trụ học (CLASS, SDSS), tiến hóa thiên hà, ngoại hành tinh, hợp tác STScI | https://physics-astronomy.jhu.edu/ |
| College Park, MD | University of Maryland (UMD) – Department of Astronomy | `university` | Thiên văn vô tuyến/sub-mm, vật lý thiên văn năng lượng cao (cộng tác GSFC), hành tinh | https://astro.umd.edu/ |
| Newark, DE | University of Delaware – Bartol Research Institute | `university` | Vật lý thiên văn hạt (IceCube), tia vũ trụ, gió Mặt Trời và từ trường sao | https://www.bartol.udel.edu/ |

---

### Đợt 5 — Các Đại học Vùng Trung Tây (Midwest)

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu chính | Trang chính thức |
|---|---|---|---|---|
| Chicago, IL | University of Chicago – Dept. of Astronomy & Astrophysics / KICP | `university` | Vũ trụ học (SPT, CMB-S4, DES), vật lý thiên văn năng lượng cao, sao và ngoại hành tinh | https://astro.uchicago.edu |
| Evanston, IL | Northwestern University – CIERA | `university` | Thiên văn sóng hấp dẫn (LIGO), động lực học sao và cụm sao, tia X, AI thiên văn | https://ciera.northwestern.edu |
| Urbana-Champaign, IL | UIUC – Department of Astronomy | `university` | Vũ trụ học (SPT, DES), hình thành sao, đĩa tiền hành tinh, tương đối tính số | https://astro.illinois.edu/ |
| Ann Arbor, MI | University of Michigan – Department of Astronomy | `university` | Thiết bị giao thoa kế quang học (CHARA), tiến hóa thiên hà, ngoại hành tinh | https://lsa.umich.edu/astro |
| East Lansing, MI | Michigan State University – Dept. of Physics & Astronomy / FRIB | `university` | Vật lý thiên văn hạt nhân, tiến hóa sao, thiên văn tia X và thiên hà | https://frib.msu.edu/ |
| Columbus, OH | The Ohio State University – Dept. of Astronomy & CCAPP | `university` | Khảo sát thiên văn (ASAS-SN, SDSS, Roman), vũ trụ học, neutrino, ngoại hành tinh | https://ccapp.osu.edu |
| Cleveland, OH | Case Western Reserve University – Department of Astronomy | `university` | Thiên hà, cụm thiên hà, vật chất tối và vũ trụ học quan sát | https://astronomy.case.edu |
| Bloomington, IN | Indiana University Bloomington – Department of Astronomy | `university` | Thiên hà lùn, cụm sao, cấu trúc Ngân Hà và thiết bị quang học | https://astro.indiana.edu/ |
| Notre Dame, IN | University of Notre Dame – Dept. of Physics and Astronomy | `university` | Vật lý thiên văn hạt nhân (JINA-CEE), sao nghèo kim loại, ngoại hành tinh | https://physics.nd.edu/ |
| Madison, WI | University of Wisconsin–Madison – Dept. of Astronomy & WIPAC | `university` | Thiên văn neutrino (IceCube), môi trường liên sao, từ trường thiên hà | https://wipac.wisc.edu |
| Milwaukee, WI | University of Wisconsin–Milwaukee – CGCA | `university` | Sóng hấp dẫn (LIGO, NANOGrav), pulsar, tương đối tính và vật lý lỗ đen | https://uwm.edu/cgca/ |
| Minneapolis, MN | University of Minnesota – Minnesota Institute for Astrophysics (MIfA) | `university` | Sóng hấp dẫn, vũ trụ học CMB, sao khối lượng lớn, siêu tân tinh | https://cse.umn.edu/mifa |
| St. Louis, MO | Washington University in St. Louis – McDonnell Center for the Space Sciences | `university` | Thiên văn tia gamma/tia X (XL-Calibur), tia vũ trụ, vật lý thiên văn hạt | https://mcss.washu.edu/ |

---

### Đợt 6 — Các Đại học Vùng Miền Nam & Texas

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu chính | Trang chính thức |
|---|---|---|---|---|
| Charlottesville, VA | University of Virginia (UVA) – Department of Astronomy | `university` | Thiên văn vô tuyến/hồng ngoại (liên kết NRAO), hình thành sao, hóa học thiên văn | https://astronomy.as.virginia.edu/ |
| Chapel Hill, NC | UNC Chapel Hill – Dept. of Physics and Astronomy | `university` | Vũ trụ học, ngoại hành tinh, sao biến quang và mạng lưới kính tự động Skynet | https://physics.unc.edu/ |
| Durham, NC | Duke University – Dept. of Physics (Cosmology & Astrophysics) | `university` | Vũ trụ học quan sát (LSST, Roman, DES), siêu tân tinh loại Ia | https://physics.duke.edu/ |
| Atlanta, GA | Georgia Tech – Center for Relativistic Astrophysics (CRA) | `university` | Lỗ đen siêu khối lượng, sóng hấp dẫn (LIGO), vật lý thiên văn neutrino (IceCube) | https://physics.gatech.edu/ |
| Atlanta, GA | Georgia State University – Dept. of Physics & Astronomy (CHARA Array) | `university` | Giao thoa kế quang học độ phân giải siêu cao (CHARA), sao đôi, ngoại hành tinh | https://chara.gsu.edu/ |
| Gainesville, FL | University of Florida – Department of Astronomy | `university` | Thiết bị hồng ngoại (GTC), hình thành sao và hành tinh, tiến hóa thiên hà | https://astro.ufl.edu/ |
| Nashville, TN | Vanderbilt University – Dept. of Physics and Astronomy | `university` | Sóng hấp dẫn (NANOGrav), ngoại hành tinh, sao lùn, Fisk–Vanderbilt Bridge | https://as.vanderbilt.edu/physics-astronomy/ |
| Baton Rouge, LA | Louisiana State University (LSU) – Dept. of Physics and Astronomy | `university` | Thiên văn sóng hấp dẫn (gắn với đài LIGO Livingston), tia gamma và sao đặc | https://www.lsu.edu/physics |
| Austin, TX | UT Austin – Department of Astronomy & McDonald Observatory | `university` | Quang phổ sao và thiên hà (HET, GMT), năng lượng tối (HETDEX), ngoại hành tinh | https://astronomy.utexas.edu |
| College Station, TX | Texas A&M University – Mitchell Institute for Fundamental Physics and Astronomy | `university` | Vũ trụ học, siêu tân tinh, thiết bị quang phổ (GMT, DESI, HETDEX) | https://mitchell.tamu.edu/ |
| Houston, TX | Rice University – Department of Physics and Astronomy | `university` | Hình thành sao và đĩa tiền hành tinh, tia vũ trụ, vật lý thiên văn plasma | https://physics.rice.edu/ |

---

### Đợt 7 — Các Đại học Vùng Miền Tây Nội địa & Tây Nam

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu chính | Trang chính thức |
|---|---|---|---|---|
| Tucson, AZ | University of Arizona – Steward Observatory & LPL | `university` | Chế tạo gương kính thiên văn lớn (GMT, LBT), hồng ngoại (JWST/NIRCam), vũ trụ học | https://astro.arizona.edu/ |
| Tempe, AZ | Arizona State University (ASU) – School of Earth and Space Exploration (SESE) | `university` | Vũ trụ học tái ion hóa (JWST), thiên hà sơ khai, thiết bị vô tuyến 21cm và hành tinh | https://sese.asu.edu/ |
| Flagstaff, AZ | Northern Arizona University (NAU) – Dept. of Astronomy and Planetary Science | `university` | Khoa học hành tinh, vật thể băng và ngoại hành tinh (liên kết Lowell Observatory) | https://in.nau.edu/physics-astronomy/ |
| Boulder, CO | CU Boulder – Dept. of Astrophysical and Planetary Sciences (APS) & JILA | `university` | Vật lý thiên văn lý thuyết, lỗ đen (JILA), môi trường liên thiên hà, Mặt Trời (LASP) | https://www.colorado.edu/aps/ |
| Las Cruces, NM | New Mexico State University (NMSU) – Department of Astronomy | `university` | Vận hành Apache Point Observatory (APO/SDSS), Mặt Trời và thiên hà | https://astro.nmsu.edu/ |
| Albuquerque, NM | University of New Mexico (UNM) – Dept. of Physics and Astronomy | `university` | Thiên văn vô tuyến bước sóng dài (LWA), vật lý hạt nhân thiên văn và ngoại hành tinh | https://physics.unm.edu/ |
| Salt Lake City, UT | University of Utah – Dept. of Physics and Astronomy | `university` | Tia vũ trụ năng lượng cực cao (Telescope Array), khảo sát SDSS và động lực học thiên hà | https://www.physics.utah.edu/ |
| Bozeman, MT | Montana State University – eXtreme Gravity Institute & Solar Physics | `university` | Sóng hấp dẫn (LIGO/LISA), tương đối tính rộng và vật lý Mặt Trời | https://physics.montana.edu/gravity/ |

---

### Đợt 8 — Các Đại học & Cụm Đài quan sát Vùng Bờ Tây & Hawaii

| Thành phố, Bang | Cơ quan (`@inst`) | Loại (`type`) | Hướng nghiên cứu chính | Trang chính thức |
|---|---|---|---|---|
| Pasadena, CA | Caltech – Division of Physics, Mathematics and Astronomy (Astronomy / IPAC / LIGO Lab) | `university` | Sóng hấp dẫn (LIGO), ZTF, Palomar/Keck, TMT, ngoại hành tinh, vũ trụ học | https://www.astro.caltech.edu/ |
| Berkeley, CA | UC Berkeley – Department of Astronomy (BCCP, SSL) | `university` | Vũ trụ học (BCCP), siêu tân tinh, thiên văn vô tuyến (ATA/HERA), lỗ đen (EHT) | https://astro.berkeley.edu/ |
| Stanford, CA | Stanford University – Dept. of Physics & KIPAC | `university` | Vũ trụ học, thấu kính hấp dẫn, tia X, vật chất tối và thiết bị không gian | https://kipac.stanford.edu/ |
| Los Angeles, CA | UCLA – Department of Physics and Astronomy | `university` | Trung tâm Ngân Hà và lỗ đen Sgr A* (quang học thích ứng), ngoại hành tinh, vũ trụ học | https://astro.ucla.edu/ |
| Santa Barbara / Goleta, CA | UC Santa Barbara – Dept. of Physics & KITP; Las Cumbres Observatory (LCO) | `university` / `institute` | Thiên văn biến quang toàn cầu (LCO), vật lý thiên văn lý thuyết (KITP), thiết bị MKID | https://www.kitp.ucsb.edu/ |
| Santa Cruz, CA | UC Santa Cruz – Dept. of Astronomy & Astrophysics (UCO/Lick) | `university` | Hình thành thiên hà, siêu tân tinh, ngoại hành tinh, quang học thích ứng (Keck/TMT) | https://astronomy.ucsc.edu/ |
| La Jolla (San Diego), CA | UC San Diego – Department of Astronomy and Astrophysics | `university` | Vũ trụ học CMB (Simons Observatory), sao lùn nâu, môi trường liên sao | https://astro.ucsd.edu/ |
| Irvine, CA | UC Irvine – Dept. of Physics and Astronomy (Center for Cosmology) | `university` | Mô phỏng hình thành thiên hà (FIRE), vật chất tối, vũ trụ học | https://www.physics.uci.edu/ |
| Davis, CA | UC Davis – Dept. of Physics and Astronomy | `university` | Vũ trụ học quan sát (LSST, SPT, DESI), thấu kính hấp dẫn và tiến hóa thiên hà | https://physics.ucdavis.edu/ |
| Riverside, CA | UC Riverside – Dept. of Physics and Astronomy | `university` | Tiến hóa thiên hà ở dịch chuyển đỏ cao (JWST), vũ trụ học và vật chất tối | https://www.physics.ucr.edu/ |
| Seattle, WA | University of Washington – Dept. of Astronomy & DiRAC Institute | `university` | Khảo sát bầu trời lớn (Vera C. Rubin/LSST), dữ liệu lớn, sinh học vũ trụ | https://astro.washington.edu/ |
| Honolulu / Hilo, HI | University of Hawaiʻi at Mānoa – Institute for Astronomy (IfA) | `university` | Kính thiên văn Maunakea & Haleakalā (Pan-STARRS, Atlas), ngoại hành tinh, Mặt Trời | https://www.ifa.hawaii.edu/ |
| Waimea / Hilo, HI | Cụm Đài quan sát Maunakea (W. M. Keck Observatory, Subaru Telescope, CFHT, EAO/JCMT) | `institute` | Vận hành hệ thống kính thiên văn quang–hồng ngoại & sub-mm hàng đầu thế giới | https://www.keckobservatory.org/ |
