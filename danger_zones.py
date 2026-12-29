import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pdf import st, section_bar, question_block, on_page, NAVY, EXPL_BG, HL, HL_BORDER
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, PageBreak, KeepTogether)

cell = ParagraphStyle("c", fontName="DV", fontSize=8.6, leading=11.2)
cellb = ParagraphStyle("cb", fontName="DV-B", fontSize=8.6, leading=11.2)
head = ParagraphStyle("h", fontName="DV-B", fontSize=8.8, leading=11.2, textColor=colors.white)
intro = ParagraphStyle("i", fontName="DV", fontSize=9.4, leading=13)
pearl = ParagraphStyle("p", fontName="DV-B", fontSize=9.2, leading=12.5)

def fmt(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # [[text]] -> highlighted key fact
    return re.sub(r"\[\[(.+?)\]\]", r"<span backColor='#FFF176'><b>\1</b></span>", t)

def zone_table(rows):
    data = [[Paragraph("Danger zone / structure", head), Paragraph("Landmark &amp; safe distance", head),
             Paragraph("How to stay safe / what goes wrong", head)]]
    for a, b, c in rows:
        data.append([Paragraph(fmt(a), cellb), Paragraph(fmt(b), cell), Paragraph(fmt(c), cell)])
    t = Table(data, colWidths=[42*mm, 68*mm, 64*mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), NAVY), ("VALIGN", (0,0), (-1,-1), "TOP"),
                           ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, EXPL_BG]),
                           ("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#C5CED8")),
                           ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    return t

def pearl_box(text):
    t = Table([[Paragraph("★ Exam pearl: " + fmt(text), pearl)]], colWidths=[174*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), HL), ("BOX", (0,0), (-1,-1), 0.8, HL_BORDER),
                           ("LEFTPADDING", (0,0), (-1,-1), 7), ("TOPPADDING", (0,0), (-1,-1), 5),
                           ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
    return t

SECTIONS = [
("1. The Danger Triangle of the Face", None, [
 ("Danger triangle (\"triangle of death\")",
  "From the [[two corners of the mouth up to the bridge of the nose]]: upper lip, nose and medial cheeks.",
  "Veins here (facial and angular veins) connect with the [[superior ophthalmic vein]] and, through the deep facial vein, with the [[pterygoid plexus]]. Both drain to the [[cavernous sinus]]. They are classically described as valveless, so infection can flow backwards."),
 ("Complication",
  "Squeezing a furuncle, or a canine or upper incisor infection spreading to the infraorbital space.",
  "[[Cavernous sinus thrombosis]]: proptosis, chemosis, ophthalmoplegia (CN VI is usually first), fever and a headache that spreads to the other eye. Treat with high-dose IV antibiotics and drainage of the source."),
], "The danger triangle drains to the cavernous sinus through the [[ophthalmic veins]] (in front) and the [[pterygoid plexus]] (behind). The first cranial nerve palsy in cavernous sinus thrombosis is usually [[CN VI (abducens)]], because it runs free inside the sinus."),

("2. Seckel's 7 Facial Danger Zones (nerves)", None, [
 ("Zone 1 – Great auricular nerve",
  "[[6.5 cm below the external auditory canal]] at the midpoint of the SCM (McKinney's point).",
  "It crosses superficially on the SCM, deep to the platysma. Injury causes numbness of the ear lobe and lower ear, and a painful neuroma (facelift, parotidectomy, neck incisions)."),
 ("Zone 2 – Temporal (frontal) branch of CN VII",
  "Pitanguy's line: [[0.5 cm below the tragus to 1.5 cm above the lateral end of the eyebrow]]. It crosses the zygomatic arch [[0.8–3.5 cm (mean 2 cm) in front of the external auditory canal]] (Al-Kayat & Bramley).",
  "Above the arch the nerve lies [[within the temporoparietal (superficial temporal) fascia]]. Dissect deep to the superficial layer of the deep temporal fascia. Injury causes a forehead palsy and brow ptosis."),
 ("Zone 3 – Marginal mandibular branch",
  "Mid-mandible, about [[2 cm below the oral commissure]], where it crosses the [[facial artery and vein at the antegonial notch]].",
  "Dingman & Grabb: behind the facial artery it is above the lower border in 81% and up to 1 cm below it in 19%. Place the incision [[1.5–2 cm below the lower border]]. Dissect deep to the investing fascia and turn the facial vein up (Hayes Martin)."),
 ("Zone 4 – Zygomatic &amp; buccal branches",
  "A triangle over the cheek: front edge of the masseter, the malar eminence and the [[lateral border of zygomaticus major]].",
  "The branches leave the parotid [[deep to the parotideomasseteric fascia]]. Injury causes weak eye closure and smile asymmetry (approaches to the ZMC and the cheek, facelift)."),
 ("Zone 5 – Supraorbital &amp; supratrochlear nerves",
  "Supraorbital notch/foramen in the [[mid-pupillary line]] (about 2.5 cm from the midline). The supratrochlear nerve is about 1 cm further medial.",
  "Coronal and brow approaches: release the nerve from a foramen with a small osteotome. Injury causes forehead and scalp numbness."),
 ("Zone 6 – Infraorbital nerve",
  "[[About 7–10 mm below the infraorbital rim]] in the mid-pupillary line.",
  "Subciliary or transconjunctival approaches, ZMC/orbital floor fractures, Le Fort I (keep the vestibular incision and dissection below it). Injury causes numbness of the cheek, side of the nose and upper lip."),
 ("Zone 7 – Mental nerve",
  "Mid-pupillary line, [[below the 2nd premolar]] (between the premolars), about halfway up the mandible.",
  "Genioplasty, symphysis fractures, implants. Beware the [[anterior loop]]: keep implants and osteotomies a safe distance mesial to the foramen. Injury causes numbness of the lip and chin."),
], "Pitanguy's line runs from [[0.5 cm below the tragus to 1.5 cm above the lateral eyebrow]]. The marginal mandibular branch can lie [[up to 1–2 cm below the mandible]] behind the facial artery."),

("3. Facial Nerve – Surgical Approaches", None, [
 ("Main trunk (parotidectomy, retromandibular approach)",
  "[[About 1 cm deep, inferior and anterior to the tragal pointer]]. [[6–8 mm deep to the tympanomastoid suture]]. Lies along the upper border of the [[posterior belly of digastric]].",
  "Find the trunk before following the branches. Retrograde dissection from a peripheral branch is used for revisions. In [[children under 2]] there is no mastoid tip, so the nerve is very superficial."),
 ("Preauricular (TMJ) approach",
  "Temporal branch crosses the arch [[0.8–3.5 cm in front of the bony canal]].",
  "Cut through the superficial layer of the temporalis fascia at the root of the zygoma, at 45° towards the front. Dissect under the periosteum of the arch. Keep the dissection to about the first 2 cm."),
 ("Coronal approach",
  "The frontal branch runs in the superficial temporal fascia.",
  "Cut the superficial layer of the deep temporal fascia [[about 2–3 cm above the arch]] (from the root of the zygoma to the lateral orbital rim). Dissect in the superficial temporal fat pad down to the arch."),
 ("Retromandibular / Risdon / high cervical",
  "Retromandibular: cervical and marginal branches and the [[retromandibular vein]] in the parotid. Risdon: [[1.5–2 cm below the angle]].",
  "Dissect bluntly in line with the nerve branches. Use a nerve stimulator. Raise the flap in a plane deep to the nerve (the investing fascia)."),
 ("Inferior alveolar nerve block",
  "Needle [[too far back, into the parotid]].",
  "Causes a temporary facial palsy (Bell's-palsy-like). Reassure, and protect the eye until it wears off."),
], "The facial nerve trunk is about [[1 cm deep, inferior and anterior to the tragal pointer]] and [[6–8 mm deep to the tympanomastoid suture]]."),

("4. Orbit", None, [
 ("Medial wall – \"24-12-6 rule\"",
  "From the anterior lacrimal crest: [[anterior ethmoidal artery 24 mm]] → [[posterior ethmoidal artery a further 12 mm]] → [[optic canal a further 6 mm]].",
  "The ethmoidal arteries mark the level of the cribriform plate (roof of the ethmoid). Stay below the frontoethmoidal suture to avoid a CSF leak."),
 ("Orbital floor dissection",
  "The optic canal is [[about 40–45 mm behind the infraorbital rim]]. Keep floor dissection to about 35 mm, up to the posterior ledge.",
  "Too deep risks the optic nerve and the inferior orbital fissure (infraorbital vessels). Always check pupils and vision after an orbital repair."),
 ("Inferior oblique &amp; lacrimal system",
  "The inferior oblique starts on the [[anteromedial floor]], just lateral to the lacrimal sac fossa.",
  "Medial transconjunctival or transcaruncular extension: injury causes diplopia (vertical). Cutting the canaliculi causes epiphora."),
 ("Retrobulbar haemorrhage",
  "After orbital or ZMC trauma or surgery: pain, proptosis, falling vision, [[relative afferent pupillary defect]].",
  "Do an [[immediate lateral canthotomy and inferior cantholysis]] (within about 90 minutes), plus mannitol, acetazolamide and steroids."),
 ("Superior orbital fissure / orbital apex",
  "SOF: CN III, IV, V1, VI. Apex: [[also CN II]].",
  "This follows high-energy fractures. Image with CT, and decompress or reduce if needed."),
], "Medial orbital wall: [[24-12-6 mm]] (anterior ethmoidal artery – posterior ethmoidal artery – optic canal, measured from the anterior lacrimal crest)."),

("5. Orthognathic Surgery", None, [
 ("Le Fort I – pterygomaxillary dysjunction",
  "The [[internal maxillary artery lies about 25 mm above]] the lowest point of the pterygomaxillary junction (Turvey & Fonseca).",
  "Use a curved osteotome placed low and pointed [[medially and down]]. Injury causes severe bleeding, and in rare cases damage at the skull base (CN, carotid)."),
 ("Le Fort I – descending palatine artery",
  "About [[35–38 mm behind the piriform aperture]] on the lateral nasal wall.",
  "Stop the lateral nasal wall cut short of it, or protect it. If it is cut, the posterior maxilla relies on the ascending palatine and ascending pharyngeal arteries."),
 ("BSSO – IAN",
  "The lingula and mandibular foramen: the medial cut goes [[just above the lingula]] (Hunsuck: ending just behind it). The canal runs [[close to the buccal cortex in the molar region]] in some patients.",
  "Split with spreaders, not by levering against the canal. Free the nerve from the proximal segment. Bicortical screws are placed above the canal."),
 ("BSSO / IVRO – vessels",
  "Medial: the [[inferior alveolar artery]]. IVRO: the [[masseteric artery]] at the sigmoid notch and the maxillary artery medial to the condylar neck.",
  "Keep retractors under the periosteum on the medial ramus. For IVRO make the cut behind the antilingula."),
 ("Genioplasty",
  "Mental foramina and the [[anterior loop]]. Make the cut [[at least 4–5 mm below the foramina]] (and below the apices of the canines).",
  "Too high a cut gives lip numbness or devitalised teeth. Keep the lingual muscle pedicle attached (blood supply, airway)."),
], "The maxillary artery is about [[25 mm above]] the lowest point of the pterygomaxillary junction, so point the osteotome [[low, medially and down]]."),

("6. Dentoalveolar &amp; Implant Danger Zones", None, [
 ("Lingual nerve at the mandibular third molar",
  "About [[2–3 mm below the lingual crest and about 0.5–1 mm medial to the lingual plate]]. In up to about 1 in 6 people it is [[at or above the crest]].",
  "Use a buccal approach and do not cut lingually. Place the distal relieving incision [[angled buccally]]. Use lingual retraction only under the periosteum."),
 ("IAN at the third molar",
  "Rood & Shehab signs (root darkening, interruption of the white line, canal diversion…).",
  "Get a CBCT when the signs are present. Consider coronectomy."),
 ("Anterior mandible – lingual concavity (implants)",
  "[[Sublingual artery]] (from the lingual artery) and [[submental artery]] (from the facial artery) enter through the lingual foramina.",
  "Perforating the lingual cortex causes a [[floor-of-mouth haematoma, a raised tongue and airway obstruction]]. Secure the airway and tie off the vessel. Plan with CBCT."),
 ("Posterior mandible – submandibular fossa / IAN",
  "Keep implants [[2 mm above the IAN canal]]. The submandibular fossa undercut lies below the mylohyoid ridge.",
  "Perforation causes paraesthesia or a submandibular haematoma. Measure on CBCT, not on a panoramic radiograph alone."),
 ("Palate – greater palatine artery (palatal graft)",
  "From the premolar CEJ: [[7 mm (shallow), 12 mm (average), 17 mm (high vault)]] (Reiser).",
  "Harvest between the [[distal of the canine and the mesial of the 1st molar]]. Behind that the artery comes out of the greater palatine foramen (opposite the 3rd molar)."),
 ("Maxillary sinus lateral window",
  "The intraosseous [[posterior superior alveolar artery]] anastomosis lies about 15–20 mm above the crest.",
  "Check the CBCT. Use piezo, or a window design that goes around the artery. Look for septa (Underwood) and avoid tearing the membrane."),
 ("Maxillary 3rd molar",
  "Tuberosity, sinus floor, [[infratemporal fossa]].",
  "Use a distal retractor to stop the tooth being pushed up and back. A tooth pushed into the infratemporal fossa is retrieved later once it has fibrosed in place."),
], "Anterior mandible implant perforation → [[sublingual/submental artery]] bleeding → [[floor-of-mouth haematoma and airway obstruction]]."),

("7. Neck &amp; Airway", None, [
 ("Spinal accessory nerve (posterior triangle)",
  "Comes out [[about 1 cm above Erb's point]] (where the great auricular nerve wraps round the SCM). In level IIB it runs across the IJV.",
  "Injury causes shoulder droop, winging and pain (\"shoulder syndrome\"). Find and protect it in level II and V dissection."),
 ("Hypoglossal nerve",
  "Below the [[digastric tendon]], deep to the ranine veins, crossing the ICA/ECA loop.",
  "Control the ranine veins carefully. Injury makes the tongue deviate [[towards the injured side]]."),
 ("Thoracic duct",
  "[[Left level IV]], behind the IJV where it joins the subclavian vein.",
  "Chyle leak (milky drainage, high triglycerides). Treat with a medium-chain-triglyceride diet, octreotide or re-exploration."),
 ("Phrenic nerve &amp; brachial plexus",
  "On the [[scalenus anterior]], deep to the prevertebral fascia.",
  "Keep the dissection superficial to the prevertebral fascia. Injury causes a raised hemidiaphragm."),
 ("Danger space (space 4)",
  "Between the [[alar and prevertebral fascia]], from the skull base to the diaphragm.",
  "Infection spreads to the [[posterior mediastinum]] (mediastinitis). Get a CT neck and chest early."),
 ("Cricothyroidotomy",
  "Cricothyroid arteries cross the [[upper part of the membrane]].",
  "Cut through the [[lower part]] of the membrane, just above the cricoid. Not for children under about 12 (needle cricothyroidotomy instead)."),
 ("Tracheostomy",
  "Use [[rings 2–3 (or 3–4)]]. Avoid the first ring (subglottic stenosis). The thyroid isthmus covers rings 2–4.",
  "A [[high-riding brachiocephalic (innominate) artery]] can cause a tracheo-innominate fistula and sudden massive bleeding (sentinel bleed)."),
], "The spinal accessory nerve leaves the SCM about [[1 cm above Erb's point]]. Cut a cricothyroidotomy through the [[lower]] part of the membrane."),

("8. Graft &amp; Flap Donor Sites", None, [
 ("Anterior iliac crest",
  "[[Lateral femoral cutaneous nerve]] at and below the ASIS.",
  "Keep the incision and the bone harvest [[at least 1–2 cm (ideally 2–3 cm) behind the ASIS]]. Injury causes meralgia paraesthetica. Taking bone too close to the ASIS risks an avulsion fracture."),
 ("Fibula",
  "[[Common peroneal nerve]] at the fibular neck. Ankle stability at the distal end.",
  "Leave [[6–7 cm of bone at each end]]. Check for peronea arteria magna (CTA or Doppler) before surgery."),
 ("Radial forearm",
  "[[Superficial branch of the radial nerve]] and the cephalic vein. The hand depends on the ulnar artery.",
  "Do an [[Allen test]] first. Keep the paratenon over the tendons so the skin graft takes."),
 ("Costochondral graft",
  "[[Pleura]] under the perichondrium.",
  "Dissect under the perichondrium. Do a Valsalva test with saline in the wound to check for pneumothorax."),
 ("Calvarial graft",
  "[[Superior sagittal sinus]] in the midline. The dura is under the inner table.",
  "Take the graft from the parietal bone [[at least 2 cm lateral to the midline]], outer table only."),
], "Fibula: leave [[6–7 cm at each end]]. Calvarium: stay [[≥2 cm off the midline]]. Iliac crest: stay [[behind the ASIS]] (lateral femoral cutaneous nerve)."),
]

MCQS = [
("Infection in the facial 'danger triangle' reaches the cavernous sinus mainly through the:",
 ["External jugular vein", "Superior ophthalmic vein and pterygoid plexus", "Internal carotid artery", "Retromandibular vein only", "Lingual vein"], "B",
 "The angular and facial veins connect with the ophthalmic veins (in front) and, through the deep facial vein, with the pterygoid plexus (behind). Both drain into the cavernous sinus."),
("The first cranial nerve palsy usually seen in cavernous sinus thrombosis is:",
 ["Oculomotor", "Trochlear", "Abducens", "Ophthalmic division of V", "Optic"], "C",
 "CN VI runs free within the sinus next to the ICA. CN III, IV, V1 and V2 lie in the lateral wall."),
("Pitanguy's line, marking the course of the frontal branch of the facial nerve, runs from:",
 ["The tragus to the lateral canthus", "0.5 cm below the tragus to 1.5 cm above the lateral eyebrow", "The mastoid to the lateral eyebrow", "The angle of the mandible to the lateral canthus", "The ear lobe to the midline of the forehead"], "B",
 "The frontal branch crosses the middle third of the zygomatic arch and then runs in the temporoparietal fascia."),
("In a preauricular TMJ approach, the temporal branch crosses the zygomatic arch how far in front of the bony external auditory canal (Al-Kayat & Bramley)?",
 ["0–0.5 cm", "0.8–3.5 cm (mean about 2 cm)", "4–5 cm", "5–6 cm", "Always exactly 1 cm"], "B",
 "So keep the dissection deep to the superficial layer of the temporalis fascia in the first 2 cm."),
("Seckel's danger zone 1 (McKinney's point) puts which nerve at risk?",
 ["Marginal mandibular", "Great auricular", "Spinal accessory", "Auriculotemporal", "Transverse cervical"], "B",
 "The great auricular nerve crosses the mid-SCM 6.5 cm below the external auditory canal."),
("The main trunk of the facial nerve lies about how deep to the tympanomastoid suture?",
 ["1–2 mm", "6–8 mm", "15 mm", "20 mm", "25 mm"], "B",
 "Other landmarks: 1 cm deep, inferior and anterior to the tragal pointer, and the upper border of the posterior belly of digastric."),
("Using the 24-12-6 rule, the optic canal lies how far behind the anterior lacrimal crest?",
 ["24 mm", "30 mm", "36 mm", "42 mm", "50 mm"], "D",
 "24 mm to the anterior ethmoidal artery, then 12 mm more to the posterior ethmoidal artery, then 6 mm more to the optic canal: 42 mm in total."),
("During Le Fort I pterygomaxillary dysjunction, the internal maxillary artery lies about how far above the lowest point of the PTM junction?",
 ["5 mm", "10 mm", "25 mm", "45 mm", "60 mm"], "C",
 "Turvey & Fonseca: about 25 mm. Place the osteotome low and point it medially and down."),
("A palatal connective-tissue graft in a patient with an average palatal vault can be taken safely up to about what distance from the premolar CEJ (Reiser)?",
 ["3 mm", "7 mm", "12 mm", "17 mm", "25 mm"], "C",
 "7 mm (shallow vault), 12 mm (average), 17 mm (high vault) to the greater palatine neurovascular bundle."),
("Perforating the lingual cortex of the anterior mandible during implant drilling is most dangerous because of:",
 ["IAN injury", "Bleeding from the sublingual/submental artery with a floor-of-mouth haematoma and airway obstruction", "Mental nerve injury", "Sinus perforation", "Lingual nerve injury"], "B",
 "The airway has to be secured first. Then compress and tie off the vessel."),
("The spinal accessory nerve leaves the posterior border of the SCM about:",
 ["1 cm above Erb's point", "5 cm above the clavicle exactly at the midpoint", "At the mastoid tip", "1 cm below Erb's point", "At the level of the cricoid"], "A",
 "Erb's point is where the great auricular nerve wraps round the SCM. The SAN comes out about 1 cm above it."),
("A cricothyroidotomy incision should go through the:",
 ["Upper part of the cricothyroid membrane", "Lower part of the cricothyroid membrane", "First tracheal ring", "Thyroid cartilage", "Thyrohyoid membrane"], "B",
 "The cricothyroid arteries cross the upper part of the membrane."),
("To avoid the lateral femoral cutaneous nerve when harvesting anterior iliac crest bone, the incision should:",
 ["Start right at the ASIS", "Start at least 1–2 cm behind the ASIS", "Run along the inguinal ligament", "Be medial to the ASIS", "Be on the posterior crest only"], "B",
 "Injury to the lateral femoral cutaneous nerve causes meralgia paraesthetica (numbness of the anterolateral thigh)."),
("When harvesting a fibula free flap, how much bone should be left at each end?",
 ["1–2 cm", "3–4 cm", "6–7 cm", "10–12 cm", "None"], "C",
 "Proximally this protects the common peroneal nerve; distally it keeps the ankle mortise stable."),
("Behind the facial artery, the marginal mandibular branch lies below the inferior border of the mandible in about what share of patients (Dingman & Grabb)?",
 ["0%", "19%", "50%", "81%", "100%"], "B",
 "Behind the facial artery it lies above the border in 81% and below it (up to 1 cm) in 19%. In front of the facial artery it lies above the border in 100%."),
]

def build(out):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
                          title="Danger Zones in Oral & Maxillofacial Surgery", author="Claude")
    doc.addPageTemplates([PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height)], onPage=on_page)])
    s = [Spacer(1, 8*mm), Paragraph("Danger Zones in Oral &amp; Maxillofacial Surgery", st["title"]), Spacer(1, 3*mm),
         Paragraph("High-yield board review: anatomy at risk, safe distances and exam pearls", st["sub"]), Spacer(1, 6*mm),
         Paragraph("Key numbers and facts are <span backColor='#FFF176'><b>highlighted in yellow</b></span>. "
                   "Sources: Hupp <i>Contemporary OMFS</i> 7th ed.; Ellis &amp; Zide <i>Surgical Approaches to the Facial Skeleton</i>; "
                   "Seckel <i>Facial Danger Zones</i>; Fonseca; Miloro/Peterson. Measured distances are averages: anatomy "
                   "varies, so plan each case on imaging.", intro), Spacer(1, 6*mm)]
    for title, _, rows, p in SECTIONS:
        s += [section_bar(title.replace("&amp;", "&")), Spacer(1, 5), zone_table(rows),
              Spacer(1, 5), pearl_box(p), Spacer(1, 12)]
    s += [PageBreak(), section_bar("Self-Test: 15 Danger-Zone MCQs"), Spacer(1, 8)]
    for i, (stem, opts, ans, expl) in enumerate(MCQS, 1):
        s.append(question_block(i, stem, opts, ans, expl))
    doc.build(s)

if __name__ == "__main__":
    build(sys.argv[1])
