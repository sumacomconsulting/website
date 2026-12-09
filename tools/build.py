# Sumacom site generator. Run: python tools/build.py
# Content follows "Sumacom Website Revamp & Development Requirements" (SUM-WEB-RS-001 v1.0).
# Edit the data below and re-run; every page is regenerated.
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = os.path.join(ROOT, 'tools', 'partials')
YEAR = datetime.date.today().year
E = html.escape

PHONE = '+91 93698 11105'
TEL = '+919369811105'
WA = 'https://wa.me/919369811105'
ADDRESS = ['Block No. 7, IIT Gandhinagar, Palaj', 'Gandhinagar, Gujarat 382355', 'India']
LEGAL = 'Sumacom Consultancy Private Limited'
GSTIN = '24ABNCS2935F1Z9'
CIN = 'U31001UP2024PTC201503'          # MCA record
INCORPORATED = '23 April 2024'          # MCA record
REG_OFFICE = ['224A/1 Gyasuddinpur, Begumsarai', 'Allahabad (Prayagraj), Uttar Pradesh 211011', 'India']  # registered office per MCA record
POSITIONING = 'Engineering Chemistry. Enabling Industry.'
SUPPORTING = 'From Chemical Intelligence to Industrial Execution.'
CAPLINE = 'Research. Reverse Engineering. Process Development. Scale-up.'
HERITAGE = 'Research you can hand straight to a plant.'
SITE_URL = ''  # set to the production domain (e.g. 'https://www.example.com') to emit canonical tags and sitemap.xml

# Leadership and contacts, in display order. An empty 'email' is simply not shown.
TEAM = [
    {'name': 'Rahul Pandey', 'role': 'Co-founder', 'discipline': 'Chemical engineering', 'photo': 'portrait-2.jpg',
     'phone': '+91 93698 11105', 'email': 'rahulpandey20122003@gmail.com',
     'summary': 'Brings a chemical engineering background to process development and scale-up, and is the first point of contact for project enquiries.'},
    {'name': 'Jinious Sheth', 'role': 'Co-founder', 'discipline': 'Materials engineering', 'photo': 'portrait-1.jpg',
     'phone': '+91 63528 47062', 'email': 'shethjinious@iitgn.ac.in',
     'summary': 'Brings a materials engineering background to characterisation, formulation and product development work.'},
]

def tel_of(phone):
    return '+' + ''.join(c for c in phone if c.isdigit())

# The first person with an address receives the forms' "send by email" option and the "Email us" button.
_MAILER = next((p for p in TEAM if p.get('email')), {'email': '', 'name': ''})
EMAIL, EMAIL_NAME = _MAILER['email'], _MAILER['name']

PARTNER = {'name': 'Shankhya AI', 'url': 'https://www.shankhyaai.com', 'logo': '/assets/partners/shankhyaai-mark.svg',
           'role': 'Technology partner',
           'about': 'Shankhya AI, a website, AI and software studio based in Prayagraj, India, is Sumacom’s technology partner for its website and digital systems.'}

# ---------------------------------------------------------------- services (Section 8)
SERVICES = [
    dict(n='01', slug='chemical-characterisation-reverse-engineering', icon='search', diagram='d1',
         title='Chemical Characterisation & Reverse Engineering', short='Characterisation & Reverse Engineering',
         card='Identify what a benchmark product is made of, then rebuild and validate it at the bench so it can be manufactured locally.',
         tags=['Composition identification', 'Impurity profiling', 'Imported product reverse engineering'],
         summary='We take a benchmark product apart before we rebuild it. Using spectroscopic, chromatographic and physical characterisation, we identify a product’s composition, impurities and critical properties, then reconstruct and validate it at the bench so it can be manufactured locally.',
         problems=['An imported product needs to be manufactured in India.',
                   'A competitor product outperforms yours and the reason is unclear.',
                   'A batch fails specification or a customer complaint needs a root cause.',
                   'A raw material supplier has changed and performance has shifted.'],
         scope=[('Chemical composition identification', 'Major and minor components, functional groups and ratios.'),
                ('FTIR, GC-MS and analytical investigations', 'Method selection matched to the material.'),
                ('Raw material characterisation', 'Incoming material verification against specification.'),
                ('Impurity profiling', 'Identification and mapping of impurities and by-products.'),
                ('Benchmark product analysis', 'Side-by-side comparison with the target product.'),
                ('Imported product reverse engineering', 'Reconstruction for local manufacture.'),
                ('Failure investigation', 'Root-cause analysis of quality complaints.')],
         deliverables=['Characterisation data (spectra, chromatograms, particle-size data)', 'Findings report',
                       'Reconstructed formulation or composition estimate', 'Laboratory replication results',
                       'Recommendations for next stage'],
         inputs=['Benchmark sample(s)', 'Technical and safety datasheets', 'Target application and performance requirements', 'Known failure symptoms'],
         industries=['polymers-advanced-materials', 'specialty-fine-chemicals', 'dyes-pigments'],
         model='Decode & Diagnose', techniques=True,
         cta_h='Have a benchmark you want to make locally?', cta_b='Submit a Reverse Engineering Enquiry',
         meta_t='Chemical Reverse Engineering & Characterisation | Sumacom',
         meta_d='Reverse engineering of benchmark and imported chemical products using FTIR, GC-MS and characterisation, with bench validation for local manufacture.'),
    dict(n='02', slug='product-development-formulation', icon='beaker', diagram='d1',
         title='Product Development & Formulation Science', short='Product Development & Formulation',
         card='Develop and optimise formulations for defined performance, cost and processing requirements, documented as reproducible recipes.',
         tags=['Polymer and resin development', 'Emulsions and dispersions', 'Performance optimisation'],
         summary='We develop and optimise formulations and chemical products for defined performance, cost and processing requirements, from first laboratory batches to documented, reproducible recipes.',
         problems=['A new product is needed for a defined application or specification.',
                   'An existing formulation must change to remove a raw material, reduce cost or meet a regulation.',
                   'Product performance is inconsistent between batches.'],
         scope=[('Specialty chemical formulations', ''),
                ('Polymer and resin development', 'Including emulsions, moulding compounds and thermoset resins.'),
                ('Coatings and adhesives', ''), ('Emulsions and dispersions', ''), ('Inorganic chemical products', ''),
                ('Fine chemical intermediates', ''),
                ('Product performance optimisation', 'Performance, stability, processability and cost.')],
         deliverables=['Formulation(s) with raw-material specification', 'Laboratory batch records', 'Performance test results against target',
                       'Bench SOP (100 g to 1 kg)', 'Recommendations for scale-up'],
         inputs=['Target specification and application', 'Benchmark (if any)', 'Preferred or restricted raw materials', 'Target cost', 'Regulatory requirements'],
         industries=['polymers-advanced-materials', 'specialty-fine-chemicals', 'battery-energy-materials', 'dyes-pigments'],
         model='Develop & Scale', techniques=True,
         cta_h='Need a formulation that performs?', cta_b='Discuss a Formulation Project',
         meta_t='Specialty Chemical Formulation Development | Sumacom',
         meta_d='Formulation development for resins, emulsions, coatings, adhesives and specialty chemicals, from laboratory batches to documented SOPs.'),
    dict(n='03', slug='chemical-process-development', icon='rbflask', diagram='d2',
         title='Chemical Process Development', short='Chemical Process Development',
         card='Select the route, establish reaction conditions, improve yield and purity, and design the separation steps that make a product manufacturable.',
         tags=['Reaction route development', 'Crystallisation', 'Yield and purity improvement'],
         summary='We develop and optimise chemical process routes at the bench: selecting the route, establishing reaction conditions, improving yield and purity, and designing the separation and purification steps that make the product manufacturable.',
         problems=['A product can be made in the laboratory but not consistently or economically.',
                   'Yield or purity is below target.',
                   'An alternative route is needed for raw-material, cost, safety or environmental reasons.',
                   'Waste streams are excessive.'],
         scope=[('Reaction route development', 'Route screening informed by literature and patent review.'),
                ('Reaction kinetics and optimisation', 'Temperature, concentration, dosing, time.'),
                ('Reaction yield and purity improvement', ''),
                ('Precipitation and crystallisation', 'Control of particle size, morphology and purity.'),
                ('Separation and purification', ''), ('Waste minimisation', ''), ('Process intensification', '')],
         deliverables=['Process description', 'Optimised operating conditions', 'Laboratory batch data', 'Mass balance', 'Impurity profile',
                       'Bench and scale-up SOPs (100 g to 5 kg)', 'Recommendations for pilot stage'],
         inputs=['Target product and specification', 'Existing route (if any)', 'Raw-material availability', 'Scale and cost targets',
                 'Constraints (equipment, effluent, safety)'],
         industries=['specialty-fine-chemicals', 'dyes-pigments', 'inorganic-industrial-chemicals', 'battery-energy-materials', 'sustainable-bio-based'],
         model='Develop & Scale', techniques=True,
         cta_h='Need a process that works at scale?', cta_b='Discuss a Process Development Project',
         meta_t='Chemical Process Development & Optimisation | Sumacom',
         meta_d='Route development, reaction optimisation, crystallisation, separation and purification to improve yield, purity and manufacturability.'),
    dict(n='04', slug='process-engineering-scale-up', icon='plant', diagram='d3',
         title='Process Engineering & Scale-up', short='Process Engineering & Scale-up',
         card='Translate laboratory processes into process flow diagrams, mass and energy balances, equipment sizing and pilot-plant designs.',
         tags=['Pilot plant design', 'Mass and energy balances', 'Commissioning support'],
         summary='We translate laboratory processes into engineered processes: process flow diagrams, mass and energy balances, equipment sizing and pilot-plant designs, with support through commissioning and the first pilot batch.',
         problems=['A laboratory process must move to pilot or production scale.',
                   'Equipment must be specified for a new product line.',
                   'A plant team needs documented procedures and design data to run trials.'],
         scope=[('Laboratory-to-pilot scale-up', 'Bench SOPs (100 g to 1 kg), scale-up SOPs (2 to 5 kg), pilot-plant designs (up to 1,000 kg).'),
                ('Process flow diagrams', ''), ('Mass and energy balances', ''), ('Equipment sizing and selection', ''),
                ('Process engineering', ''), ('Pilot plant design', ''), ('Process control and instrumentation', ''),
                ('Commissioning support', 'Support during pilot trials at the client’s plant.')],
         deliverables=['Process flow diagram', 'Mass and energy balance', 'Equipment list and specifications', 'Pilot-plant design package',
                       'Scale-up SOP', 'Cost analysis', 'Trial support report'],
         inputs=['Laboratory process data or Sumacom development report', 'Target capacity', 'Site utilities', 'Existing equipment', 'Applicable standards'],
         industries=['polymers-advanced-materials', 'specialty-fine-chemicals', 'battery-energy-materials', 'dyes-pigments',
                     'inorganic-industrial-chemicals', 'sustainable-bio-based'],
         model='Develop & Scale', techniques=False,
         cta_h='Ready to scale?', cta_b='Discuss Scale-up Requirements',
         meta_t='Chemical Process Scale-up & Pilot Plant Design | Sumacom',
         meta_d='Laboratory-to-pilot scale-up, process flow diagrams, mass and energy balances, equipment selection and pilot-plant design.'),
    dict(n='05', slug='industrial-process-optimisation', icon='reactor', diagram='d4',
         title='Industrial Process Optimisation', short='Industrial Process Optimisation',
         card='Diagnose and improve running processes: find the root cause of quality problems and improve cost, efficiency and consistency.',
         tags=['Plant troubleshooting', 'Cost reduction', 'Quality and consistency'],
         summary='We diagnose and improve running processes: identifying root causes of quality problems, reducing cost and improving efficiency and consistency on existing plant.',
         problems=['A running process produces off-specification batches or unexpected by-products.',
                   'Production cost or consumption of raw materials, energy or utilities is too high.',
                   'Batch-to-batch variability affects customers.'],
         scope=[('Existing plant troubleshooting', ''), ('Production cost reduction', ''), ('Process efficiency improvements', ''),
                ('Process modification', ''), ('Quality and consistency improvement', ''), ('Resource and energy optimisation', '')],
         deliverables=['Diagnostic report with root cause and evidence', 'Improvement options with estimated impact (only where data supports it)',
                       'Revised SOP', 'Implementation support plan'],
         inputs=['Process description', 'Batch records', 'Quality data', 'Sample of good and off-specification product', 'Utilities and consumption data'],
         industries=['inorganic-industrial-chemicals', 'specialty-fine-chemicals', 'polymers-advanced-materials', 'dyes-pigments'],
         model='Decode & Diagnose or Develop & Scale', techniques=True,
         cta_h='Is a process underperforming?', cta_b='Request a Process Diagnosis',
         meta_t='Industrial Process Optimisation & Troubleshooting | Sumacom',
         meta_d='Root-cause analysis and optimisation of running chemical processes to improve quality, consistency, cost and efficiency.'),
    dict(n='06', slug='technical-intelligence-feasibility', icon='doc', diagram=None,
         title='Technical Intelligence & Feasibility Studies', short='Technical Intelligence & Feasibility',
         card='Assess technologies, routes and markets before capital is committed, with patent reviews, process economics and techno-economic analysis.',
         tags=['Patent and literature investigations', 'Techno-economic analysis', 'Technology transfer support'],
         summary='We assess technologies, routes and markets before capital is committed: patent and literature investigations, raw-material assessment, process economics and techno-economic analysis, with documentation that supports technology transfer.',
         problems=['A company is evaluating whether to manufacture a product.',
                   'Several routes are possible and need comparison.',
                   'Investors or management need a techno-economic basis for a decision.'],
         scope=[('Patent and literature investigations', 'Routes compared.'), ('Technology assessment', ''), ('Manufacturing feasibility', ''),
                ('Raw material assessment', ''), ('Process economics', ''), ('Techno-economic analysis', ''), ('Technical documentation', ''),
                ('Technology transfer support', ''), ('Application and market studies', 'Uses, costs and export markets.')],
         deliverables=['Feasibility report', 'Route comparison', 'Techno-economic model (capital and operating cost estimates, sensitivity)',
                       'Technical dossier', 'Technology transfer documentation'],
         inputs=['Product and intended market', 'Capacity range', 'Location', 'Known routes', 'Budget and decision timeline'],
         industries=['battery-energy-materials', 'sustainable-bio-based', 'polymers-advanced-materials', 'specialty-fine-chemicals'],
         model='Decode & Diagnose', techniques=False,
         cta_h='Evaluating a new product or technology?', cta_b='Request a Feasibility Study',
         meta_t='Techno-Economic Analysis & Feasibility Studies | Sumacom',
         meta_d='Patent and literature studies, technology assessment, raw-material evaluation, process economics and techno-economic analysis.'),
]
SVC = {s['n']: s for s in SERVICES}

# ---------------------------------------------------------------- industries (Section 9)
INDUSTRIES = [
    dict(slug='polymers-advanced-materials', title='Polymers & Advanced Materials', icon='chain',
         overview='Resins, emulsions, moulding compounds and elastomers underpin coatings, laminates, consumer goods and industrial components. Performance depends on composition, molecular architecture and processing, which makes formulation knowledge a competitive asset.',
         challenges=['Replicating imported resins and emulsions with locally available monomers.',
                     'Meeting formaldehyde-emission or styrene-reduction requirements.',
                     'Controlling particle size, viscosity and stability in emulsions.',
                     'Consistent curing and mechanical performance in thermosets.'],
         services=['01', '02', '03', '04'],
         apps=['Styrene-acrylic emulsions', 'Melamine-formaldehyde compounds', 'E0 urea-formaldehyde resin',
               'Unsaturated and isophthalic polyester resins', 'Polyurethane elastomers'],
         tile=['Styrene-acrylic emulsion', 'Melamine-polyester moulding compound', 'Polyurethane elastomer'],
         cta='Developing or replicating a resin, emulsion or moulding compound?'),
    dict(slug='specialty-fine-chemicals', title='Specialty & Fine Chemicals', icon='molecule',
         overview='Specialty and fine chemicals are produced in smaller volumes to tight specifications, where route selection, impurity control and reproducibility determine commercial viability.',
         challenges=['Route selection under raw-material and patent constraints.', 'Impurity control to customer specification.',
                     'Batch reproducibility and safe handling of reactive intermediates.', 'Documenting processes for transfer to production.'],
         services=['01', '03', '04', '06'],
         apps=['Dimethyl acetylsuccinate', 'Hydrazine hydrate 80% (peroxide-ketazine route)'],
         tile=['Dimethyl acetylsuccinate', 'Hydrazine hydrate 80%'],
         cta='Need a fine chemical route developed or scaled?'),
    dict(slug='battery-energy-materials', title='Battery & Energy Materials', icon='battery',
         overview='Battery and solar supply chains require materials with tightly controlled purity, morphology and electrochemical or electrical performance, together with recovery routes for end-of-life materials.',
         challenges=['Achieving battery-grade purity and controlled particle morphology.', 'Precipitation and crystallisation control for precursor materials.',
                     'Metal recovery from mixed end-of-life streams.', 'Conductive paste formulation for solar cell metallisation.'],
         services=['02', '03', '04', '06'],
         apps=['Battery-grade ferric phosphate', 'LFP and NMC battery recycling', 'Silver-copper paste for silicon solar cells'],
         tile=['Battery-grade ferric phosphate', 'LFP battery recycling', 'Silver-copper solar paste'],
         cta='Working on battery or energy materials?'),
    dict(slug='dyes-pigments', title='Dyes & Pigments', icon='drop',
         overview='Colourant performance depends on purity, crystal form and particle size, all determined by synthesis and finishing conditions. Process control is essential for shade consistency and yield.',
         challenges=['Shade and strength consistency between batches.', 'Control of crystal form and particle size during precipitation and finishing.',
                     'Intermediate purity and yield.', 'Effluent load from synthesis and washing.'],
         services=['01', '03', '04', '05'],
         apps=['Pigment Violet 16', 'Prussian Blue', 'Erythrosine B', 'Acid and basic dyes'],
         tile=['Pigment Violet 16', 'Prussian Blue', 'Erythrosine B'],
         cta='Need consistent colour at scale?'),
    dict(slug='inorganic-industrial-chemicals', title='Inorganic & Industrial Chemicals', icon='crystal',
         overview='Inorganic and industrial chemicals are produced in large volumes where raw-material quality, conversion efficiency, separation performance and by-product handling determine cost and product quality.',
         challenges=['Variable mineral or secondary raw-material quality.', 'Conversion efficiency in leaching and reduction steps.',
                     'Unwanted precipitates and by-products.', 'Filtration, crystallisation and drying performance.'],
         services=['01', '03', '04', '05'],
         apps=['Manganese carbonate', 'Manganese sulphate', 'Hydrazine hydrate 80%'],
         tile=['Manganese carbonate', 'Manganese sulphate', 'Hydrazine hydrate 80%'],
         cta='Improving an inorganic process or product?'),
    dict(slug='sustainable-bio-based', title='Sustainable & Bio-based Technologies', icon='leaf',
         overview='Circular and bio-based technologies convert wastes and renewable inputs into products, requiring process routes that are technically robust and economically viable.',
         challenges=['Heterogeneous and variable waste feedstocks.', 'Pre-treatment and conversion efficiency.',
                     'Recovery and purification of value from dilute streams.', 'Demonstrating economic feasibility.'],
         services=['03', '06', '04'],
         apps=['Bioethanol from cotton textile waste', 'Biofertiliser inputs', 'LFP and NMC battery recycling'],
         tile=['Bioethanol from cotton textile waste', 'Biofertiliser inputs', 'Battery recycling'],
         cta='Turning a waste stream into a product?'),
]
IND = {i['slug']: i for i in INDUSTRIES}

# ---------------------------------------------------------------- projects (Section 10.4/10.5; clients anonymised until consent)
PROJECTS = [
    dict(id='styrene-acrylic', title='Styrene-acrylic emulsion: reverse engineering to pilot-plant design', year=2025,
         client='Specialty paper manufacturer, Surat', ind=['polymers-advanced-materials'], svc=['01', '02', '04', '06'],
         scale='Pilot-plant design · 1,000 kg', featured=True,
         overview='Reverse engineering and characterisation of an imported styrene-acrylic emulsion, laboratory replication, a 1,000 kg pilot-plant design and a techno-economic study.',
         deliverables=['Characterisation', 'Laboratory replication', 'Pilot-plant design', 'Techno-economic study']),
    dict(id='pv16', title='Pigment Violet 16: 2 kg scale-up SOP', year=2026,
         client='Pigments and intermediates manufacturer, Gujarat', ind=['dyes-pigments', 'specialty-fine-chemicals'], svc=['03', '04'],
         scale='Scale-up SOP · 2 kg', featured=True,
         overview='A 2 kg scale-up SOP for Pigment Violet 16. The same engagement included a pilot-plant design for dimethyl acetylsuccinate.',
         deliverables=['2 kg scale-up SOP', 'Pilot-plant design for dimethyl acetylsuccinate']),
    dict(id='mnso4', title='Manganese sulphate from manganese dioxide: laboratory process development', year=2026,
         client='Manganese chemicals manufacturer, Gandhinagar', ind=['inorganic-industrial-chemicals'], svc=['01', '03', '05'],
         scale='Laboratory process', featured=True,
         overview='Characterisation of manganese carbonate, a root-cause study of green-mud formation and a laboratory process for manganese sulphate from manganese dioxide.',
         deliverables=['Characterisation findings', 'Root-cause study', 'Laboratory process']),
    dict(id='mf-polyester', title='Melamine-polyester moulding compound: reverse engineering', year=2026,
         client='Melamine moulding compound manufacturer, Kathwada', ind=['polymers-advanced-materials'], svc=['01', '02'],
         scale='Laboratory study', featured=False,
         overview='Reverse engineering of a melamine-modified polyester moulding compound.',
         deliverables=['Reverse-engineering study']),
    dict(id='amino-resins', title='Low-emission amino resins and moulding powders', year=2026,
         client='Melamine moulding compound manufacturer, Kathwada', ind=['polymers-advanced-materials'], svc=['02'],
         scale='Laboratory development', featured=False,
         overview='A microwave-safe melamine-formaldehyde moulding powder and an E0-grade urea-formaldehyde resin.',
         deliverables=['Formulation development']),
    dict(id='fepo4', title='Battery-grade ferric phosphate: laboratory and pilot SOPs', year=2026,
         client='Client not disclosed', ind=['battery-energy-materials'], svc=['02', '03', '04'],
         scale='Pilot SOP · 5 kg', featured=False,
         overview='Standard operating procedures for 100 g laboratory batches of battery-grade anhydrous ferric phosphate and for a 5 kg anhydrous pilot batch.',
         deliverables=['100 g laboratory SOP', '5 kg pilot SOP']),
    dict(id='ag-cu', title='Silver-copper conductive paste for solar cells', year=2026,
         client='Private client, Gujarat', ind=['battery-energy-materials'], svc=['02', '06'],
         scale='Technical report and SOP', featured=False,
         overview='Technical report and SOP for a silver-copper conductive paste used in silicon solar cell metallisation.',
         deliverables=['Technical report', 'SOP']),
    dict(id='battery-recycling', title='LFP and NMC battery recycling: R&D plan and procedures', year=2026,
         client='Private client, Gujarat', ind=['battery-energy-materials', 'sustainable-bio-based'], svc=['03', '06'],
         scale='Laboratory procedures', featured=False,
         overview='An eight-week R&D plan and laboratory procedures for recycling LFP and NMC electric-vehicle batteries.',
         deliverables=['Eight-week R&D plan', 'Laboratory procedures']),
    dict(id='dmas', title='Dimethyl acetylsuccinate: from patent analysis to process design', year=2025,
         client='Private client, Naroda, Ahmedabad', ind=['specialty-fine-chemicals', 'dyes-pigments'], svc=['01', '03', '06'],
         scale='Process design', featured=False,
         overview='Patent analysis, process design and FTIR/GC-MS characterisation for dimethyl acetylsuccinate; process studies for Erythrosine B and Prussian Blue.',
         deliverables=['Patent analysis', 'Process design', 'FTIR and GC-MS characterisation']),
    dict(id='hydrazine', title='Hydrazine hydrate 80%: process engineering documentation', year=2026,
         client='Private client, Ahmedabad', ind=['specialty-fine-chemicals', 'inorganic-industrial-chemicals'], svc=['03', '04'],
         scale='Process engineering manual', featured=False,
         overview='Process engineering manual and batch flow diagram for 80% hydrazine hydrate via the peroxide-ketazine route.',
         deliverables=['Process engineering manual', 'Batch flow diagram']),
    dict(id='pu-elastomer', title='Two-component aliphatic polyurethane elastomer', year=2026,
         client='Private client, Kathwada', ind=['polymers-advanced-materials'], svc=['02', '06'],
         scale='Technical dossier', featured=False,
         overview='A technical dossier for a two-component aliphatic polyurethane elastomer for outdoor artificial vines.',
         deliverables=['Technical dossier']),
    dict(id='bioethanol', title='Bioethanol from cotton textile waste', year=2025,
         client='Private client, Gujarat', ind=['sustainable-bio-based'], svc=['03', '06'],
         scale='Laboratory SOP', featured=False,
         overview='Literature analysis and a laboratory SOP for bioethanol from cotton textile waste.',
         deliverables=['Literature analysis', 'Laboratory SOP']),
    dict(id='biofertiliser', title='Bio-based inputs: application study for biofertiliser', year=2025,
         client='Private client, Gujarat', ind=['sustainable-bio-based'], svc=['06'],
         scale='Application study', featured=False,
         overview='Utilisation and application study of cow urine distillate and ghan powder for biofertiliser.',
         deliverables=['Utilisation and application study']),
]

PRODUCTS = [('Styrene-acrylic emulsion', 'Polymers & Advanced Materials'), ('Dimethyl acetylsuccinate', 'Specialty & Fine Chemicals'),
            ('Pigment Violet 16', 'Dyes & Pigments'), ('Manganese carbonate', 'Inorganic & Industrial Chemicals'),
            ('Manganese sulphate', 'Inorganic & Industrial Chemicals'), ('Battery-grade ferric phosphate', 'Battery & Energy Materials'),
            ('Hydrazine hydrate 80%', 'Specialty & Fine Chemicals / Inorganic & Industrial'), ('E0 urea-formaldehyde resin', 'Polymers & Advanced Materials'),
            ('Melamine-polyester moulding compound', 'Polymers & Advanced Materials'), ('Isophthalic polyester resin', 'Polymers & Advanced Materials'),
            ('Polyurethane elastomer', 'Polymers & Advanced Materials'), ('Silver-copper solar paste', 'Battery & Energy Materials'),
            ('LFP battery recycling', 'Battery & Energy Materials / Sustainable & Bio-based'), ('Erythrosine B', 'Dyes & Pigments')]

# ---------------------------------------------------------------- capabilities (Section 11)
TECHNIQUES = [('FTIR', 'Fourier-transform infrared spectroscopy: functional group identification and polymer/additive fingerprinting.'),
              ('GC-MS', 'Gas chromatography–mass spectrometry: identification and quantification of volatile and semi-volatile components.'),
              ('Particle size analysis', 'Particle size and distribution by dynamic light scattering (DLS).'),
              ('Viscometry', 'Flow behaviour of emulsions, resins and pastes.')]
TECH_NOTE = 'Instrument testing is carried out in-house or at external accredited laboratories, and the results are interpreted by Sumacom.'
CAP_B = [('Batch synthesis', 'Laboratory and bench batch synthesis with controlled dosing, temperature and atmosphere.'),
         ('Polymerisation', 'Emulsion, condensation and addition polymerisation for resins, emulsions and elastomers.'),
         ('Oxidation and reduction', 'Redox chemistry for inorganic and organic intermediates.'),
         ('Precipitation', 'Controlled precipitation for pigments, inorganic salts and battery precursors.'),
         ('Crystallisation', 'Cooling, evaporative and anti-solvent crystallisation for purity and particle-size control.'),
         ('Neutralisation', 'pH-controlled neutralisation of reaction mixtures and effluent streams.'),
         ('Solvent extraction', 'Liquid-liquid extraction for product isolation and metal recovery.'),
         ('Purification', 'Washing, recrystallisation and other purification steps to specification.')]
CAP_C = [('Solid-liquid separation', 'Selection of separation method based on particle size, slurry properties and throughput.'),
         ('Filtration', 'Filter selection, washing strategy and cake handling.'),
         ('Crystallisation', 'Design of crystallisation steps for yield, purity and filterability.'),
         ('Solvent extraction', 'Extractant selection, stage requirements and solvent recovery.'),
         ('Distillation', 'Separation of volatile components and solvent recovery.'),
         ('Adsorption', 'Removal of trace impurities and colour bodies.'),
         ('Membrane separation', 'Membrane-based concentration and purification where applicable.'),
         ('Drying', 'Drying method selection and moisture targets.'),
         ('Product purification', 'Integrated purification trains to reach product specification.')]
CAP_D = [('Process flow diagrams', 'PFDs with stream tables for design and transfer.'),
         ('Mass and energy balances', 'Balances across each unit operation for sizing and cost estimation.'),
         ('Reactor sizing', 'Volume, heat-transfer area and agitation requirements.'),
         ('Heat and mass transfer', 'Assessment of heat removal, dosing and mixing limits on scale-up.'),
         ('Mixing and agitation', 'Agitator selection and scale-up criteria.'),
         ('Equipment selection', 'Equipment lists and specifications.'),
         ('Process control', 'Control philosophy and instrumentation requirements.'),
         ('Pilot plant engineering', 'Pilot-plant designs (up to 1,000 kg batch).'),
         ('Techno-economic assessment', 'Capital and operating cost estimation and sensitivity analysis.')]
CAP_TABS = [('analytical', 'Analytical & Characterisation', None),
            ('synthesis', 'Chemical Synthesis & Reaction Engineering', CAP_B),
            ('separation', 'Separation & Purification', CAP_C),
            ('engineering', 'Process Engineering & Scale-up', CAP_D)]

# ---------------------------------------------------------------- diagrams (Section 13, Figures 5-8)
DIAGRAMS = {
    'd1': dict(title='Chemical reverse engineering', svc='01', caption='Generalised workflow. Technique list subject to the capability matrix.',
               nodes=[('Benchmark product', '', ['Sample receipt and chain of custody', 'Datasheet, SDS and label review', 'Target performance definition']),
                      ('Analytical characterisation', '', ['FTIR, GC-MS, particle size, viscosity', 'Additional techniques as required', 'External laboratory testing where needed']),
                      ('Composition assessment', '', ['Component identification', 'Impurity and additive mapping', 'Ratio estimation and data review']),
                      ('Formulation reconstruction', '', ['Candidate formulations', 'Raw material selection', 'Patent and literature cross-check']),
                      ('Laboratory validation', '', ['Bench replication batches', 'Side-by-side benchmark testing', 'Gap analysis against target']),
                      ('Process optimisation', '', ['Yield, purity and cost refinement', 'SOP and batch documentation', 'Scale-up readiness review'])]),
    'd2': dict(title='Chemical process development', svc='03', caption='Generalised workflow.',
               nodes=[('Raw materials', '', ['Grade and specification', 'Incoming quality checks', 'Stoichiometry and charge plan']),
                      ('Reaction', '', ['Route and conditions', 'Temperature, pH, time, dosing', 'Kinetics and heat of reaction']),
                      ('Separation', '', ['Solid-liquid separation', 'Phase separation / extraction', 'Mother liquor handling']),
                      ('Purification', '', ['Washing and recrystallisation', 'Distillation or adsorption', 'Impurity removal targets']),
                      ('Product recovery', '', ['Drying and size reduction', 'Yield and mass balance closure', 'Packaging considerations']),
                      ('Quality control', '', ['Assay and impurity profile', 'Specification compliance', 'Batch release documentation'])]),
    'd3': dict(title='Laboratory-to-industrial scale-up', svc='04', caption='Generalised workflow. Scale labels show the batch ranges Sumacom documents.',
               nodes=[('Laboratory', 'Bench SOPs · 100 g to 1 kg', ['Route selection and screening', 'Stoichiometry and kinetics', 'Analytical method set-up', 'Preliminary safety screening']),
                      ('Bench scale', 'Scale-up SOPs · 2 to 5 kg', ['Reproducibility across batches', 'Heat of reaction and dosing', 'Impurity profile tracking', 'Materials of construction']),
                      ('Pilot scale', 'Pilot-plant design · up to 1,000 kg', ['Heat and mass transfer limits', 'Mixing and agitation criteria', 'Filtration and drying times', 'HAZOP and batch records']),
                      ('Industrial scale', 'Client plant', ['Equipment sizing', 'Process control and utilities', 'Environmental compliance', 'Technology transfer'])]),
    'd4': dict(title='Industrial separation and recovery', svc='05', caption='Generalised workflow. Dashed line: recycle streams returned to feed preparation.', recycle=True,
               nodes=[('Feed preparation', '', ['Characterise feed stream', 'Pre-treatment and conditioning', 'Size reduction / dissolution']),
                      ('Primary separation', '', ['Filtration or centrifugation', 'Leaching / phase separation', 'Bulk impurity rejection']),
                      ('Secondary purification', '', ['Precipitation, crystallisation', 'Solvent extraction, adsorption', 'Membrane or ion exchange']),
                      ('Product recovery', '', ['Drying and finishing', 'Specification verification', 'Yield accounting']),
                      ('Waste treatment', '', ['Effluent neutralisation', 'Solid residue handling', 'Emission control']),
                      ('Recycle streams', '', ['Mother liquor recycle', 'Solvent recovery', 'Reagent regeneration'])]),
}

METHOD = [
    ('Enquiry', 'Send a sample, a CAS number or a problem description.', 'NDA signed by both parties',
     ['A sample, CAS number or problem description'], ['Initial technical discussion', 'NDA exchanged before technical disclosure'], ['NDA signed by both parties']),
    ('Feasibility and quotation', 'Literature and patent review, followed by a quotation with scope, timeline and fixed fee.', 'Quotation accepted and advance paid',
     ['Technical details shared under NDA'], ['Literature and patent review'], ['Quotation with scope, timeline and fixed fee']),
    ('Laboratory work', 'Characterisation, laboratory trials and optimisation, with external instrument testing where required.', 'Final report and SOP delivered',
     ['Accepted quotation and advance', 'Samples and target specification'], ['Characterisation', 'Laboratory trials and optimisation', 'External instrument testing where required'], ['Final report', 'Standard operating procedure (SOP)']),
    ('Pilot and transfer', 'Pilot-plant design, equipment list and support during trials at the client’s plant.', 'Complete when the plant runs the pilot batch',
     ['Final report and SOP'], ['Pilot-plant design', 'Equipment list', 'Support during trials at the client’s plant'], ['Pilot-plant design package', 'Pilot batch run at the client plant']),
]

WHY = [('reactor', 'Chemistry to plant, one team', 'The same team characterises the product, develops the process and designs the pilot plant.', '/services/process-engineering-scale-up', 'Process engineering and scale-up'),
       ('spectrum', 'Evidence with every finding', 'Reports include the spectra, chromatograms and particle-size data behind each conclusion.', '/capabilities', 'Capability matrix'),
       ('doc', 'Deliverables a plant can use', 'SOPs, process flow diagrams, mass balances, equipment lists and cost analyses.', '/services', 'Deliverables overview'),
       ('shield', 'Confidential by default', 'NDA signed before technical discussion.', '/start-a-project?nda=yes', 'Start with an NDA'),
       ('scale', 'Defined scope and fixed fees', 'Quotation with scope, timeline and fixed fee, paid by milestone.', '/services#engagement', 'Engagement models'),
       ('search', 'Import substitution focus', 'Reverse engineering of imported benchmarks for local manufacture.', '/services/chemical-characterisation-reverse-engineering', 'Reverse engineering service')]

PILLARS = [('hex', 'Research & Development', 'Bench-scale chemistry to develop products, formulations and process routes, supported by literature and patent review.', '/services/chemical-process-development'),
           ('search', 'Reverse Engineering', 'Characterisation and reconstruction of benchmark and imported products for local manufacture.', '/services/chemical-characterisation-reverse-engineering'),
           ('reactor', 'Process Engineering', 'Process flow diagrams, mass and energy balances, equipment selection and optimisation.', '/services/industrial-process-optimisation'),
           ('plant', 'Industrial Scale-up', 'Bench, pilot and plant-scale translation, documented as SOPs and pilot-plant designs.', '/services/process-engineering-scale-up')]

TECHNOLOGIES = [
    ('chemical-reactors', 'Chemical reactors', 'reactor', ['03', '04'],
     'Batch, semi-batch and continuous stirred reactors; jacketed and glass-lined vessels. We develop processes for, and specify, reactors with attention to heat transfer and materials of construction.',
     ['Batch, semi-batch and continuous stirred operation', 'Jacketed and glass-lined vessels', 'Heat-transfer area and duty', 'Materials of construction']),
    ('batch-processing', 'Batch processing systems', 'flask', ['03', '04', '05'],
     'Charging, dosing, reaction, transfer and cleaning sequences, documented in batch records that a plant team can follow.',
     ['Charging and dosing sequence', 'Reaction and hold steps', 'Transfer and cleaning', 'Batch records']),
    ('filtration', 'Filtration equipment', 'beaker', ['03', '04'],
     'Nutsche filters, filter presses and centrifuges, selected by particle size, slurry properties and throughput.',
     ['Nutsche filters', 'Filter presses', 'Centrifuges', 'Selection by particle size and throughput']),
    ('crystallisation', 'Crystallisation systems', 'crystal', ['03', '04'],
     'Cooling, evaporative and reactive crystallisers, with supersaturation control for yield, purity and filterability.',
     ['Cooling crystallisation', 'Evaporative crystallisation', 'Reactive crystallisation', 'Supersaturation control']),
    ('solvent-extraction', 'Solvent extraction', 'vial', ['03', '04'],
     'Mixer-settlers and extraction columns, with stage calculation, extractant selection and solvent recovery.',
     ['Mixer-settlers', 'Extraction columns', 'Stage calculation', 'Solvent recovery']),
    ('distillation', 'Distillation', 'rbflask', ['03', '04'],
     'Batch and continuous distillation for separating volatile components and recovering solvents.',
     ['Batch distillation', 'Continuous distillation', 'Solvent recovery']),
    ('drying', 'Drying systems', 'drop', ['03', '04'],
     'Tray, vacuum, fluid-bed and spray drying, selected against product properties and moisture targets.',
     ['Tray and vacuum drying', 'Fluid-bed drying', 'Spray drying', 'Selection criteria and moisture targets']),
    ('mixing', 'Mixing and homogenisation', 'molecule', ['02', '04'],
     'Agitator types and high-shear mixing, scaled using criteria such as power per volume and tip speed.',
     ['Agitator types', 'High-shear mixing', 'Power per volume', 'Tip speed']),
    ('fluidised-bed-coating', 'Fluidised-bed coating', 'hex', ['02', '04'], None, None),
    ('process-control', 'Process control and automation', 'spectrum', ['04', '05'],
     'Instrumentation, control loops, PLC/SCADA and batch records for consistent, documented operation.',
     ['Instrumentation', 'Control loops', 'PLC / SCADA', 'Batch records']),
    ('pilot-plant-engineering', 'Pilot plant engineering', 'plant', ['04'],
     'Pilot-plant design methodology, from process flow diagram to equipment list and trial support at the client’s plant.',
     ['Process flow diagram', 'Mass and energy balance', 'Equipment list', 'Trial support']),
]

# ---------------------------------------------------------------- helpers
def rd(p):
    with open(os.path.join(PART, p), encoding='utf8') as f:
        return f.read()

EXTRA_ICONS = {
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'wa': '<path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 8.5c0 3.5 2.5 6.5 6.5 6.5l1-1.6-2-1-1 .9c-1.2-.5-2.3-1.6-2.8-2.8l.9-1-1-2z"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'chev': '<path d="M6 9l6 6 6-6"/>',
    'leaf': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19c3-4 6-7 10-9"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5L12 13l8.5-6.5"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'gate': '<path d="M12 3l9 9-9 9-9-9z"/>',
}

def sprite():
    s = rd('sprite.svg')
    extra = ''.join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v) for k, v in EXTRA_ICONS.items())
    return s.replace('</defs>', extra + '</defs>')

def ic(name, cls='ic'):
    return '<svg class="%s" aria-hidden="true" focusable="false"><use href="#i-%s"/></svg>' % (cls, name)

LOGO_MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="M16 3l11.3 6.5v13L16 29 4.7 22.5v-13z" fill="none" stroke="currentColor" stroke-width="2"/>'
             '<circle cx="16" cy="16" r="5.2" fill="none" stroke="#22A7B4" stroke-width="2"/></svg>')

def brand(cls='brand'):
    return '<a class="%s" href="/" aria-label="Sumacom home">%s<span>sumacom</span></a>' % (cls, LOGO_MARK)

def partner_badge(dark=True):
    return ('<a class="partner" href="%s" target="_blank" rel="noopener" aria-label="%s (opens in a new tab)">'
            '<img src="%s" alt="" width="22" height="22"><span class="pw">Shankhya <b>Ai</b></span></a>') % (PARTNER['url'], PARTNER['name'], PARTNER['logo'])

def link_svc(n):
    s = SVC[n]
    return '/services/' + s['slug']

def sp_link(service=None, industry=None, nda=False):
    q = []
    if service: q.append('service=' + service)
    if industry: q.append('industry=' + industry)
    if nda: q.append('nda=yes')
    return '/start-a-project' + ('?' + '&'.join(q) if q else '')

# ---------------------------------------------------------------- layout
NAV = [('Home', '/'), ('About Us', '/about'), ('Services', '/services'), ('Industries', '/industries'),
       ('Technologies', '/technologies'), ('Projects', '/projects'), ('Contact', '/contact')]

def mega(kind):
    if kind == 'services':
        items = [(link_svc(s['n']), s['icon'], s['n'] + ' ' + s['short'], s['card']) for s in SERVICES]
        intro = ('Services', 'Six services covering the full path from a benchmark sample to a running pilot batch.', '/services', 'All services')
        feat = PROJECTS[0]
    else:
        items = [('/industries/' + i['slug'], i['icon'], i['title'], ', '.join(i['tile'])) for i in INDUSTRIES]
        intro = ('Industries', 'Where our chemistry ends up.', '/industries', 'All industries')
        feat = PROJECTS[2]
    lis = ''.join('<li><a href="%s">%s<div><strong>%s</strong><span>%s</span></div></a></li>' % (h, ic(i), E(t), E(d)) for h, i, t, d in items)
    return ('<div class="mega" id="mega-%s"><div class="wrap mega-in"><div class="mega-intro"><h3>%s</h3><p>%s</p><a class="btn-text" href="%s">%s</a></div>'
            '<ul class="mega-grid">%s</ul><a class="mega-feat" href="/projects"><span class="eyebrow">Selected project · %d</span><strong>%s</strong><span>%s</span><span class="mf-scale">%s</span></a></div></div>') % (
        kind, intro[0], E(intro[1]), intro[2], intro[3], lis, feat['year'], E(feat['title']), E(feat['client']), E(feat['scale']))

def header(cur):
    lis = []
    for label, href in NAV:
        curattr = ' aria-current="page"' if cur == href else ''
        if label in ('Services', 'Industries'):
            k = label.lower()
            lis.append('<li><button class="nav-link" type="button" data-mega aria-expanded="false" aria-controls="mega-%s"%s>%s%s</button></li>' % (
                k, ' aria-current="page"' if cur == href else '', label, ic('chev', 'ic chev')))
        else:
            lis.append('<li><a class="nav-link" href="%s"%s>%s</a></li>' % (href, curattr, label))
    svc_sub = ''.join('<li><a href="%s">%s</a></li>' % (link_svc(s['n']), E(s['title'])) for s in SERVICES)
    ind_sub = ''.join('<li><a href="/industries/%s">%s</a></li>' % (i['slug'], E(i['title'])) for i in INDUSTRIES)
    mob = ('<li><a href="/">Home</a></li><li><a href="/about">About Us</a></li>'
           '<li><button class="mnav-acc" type="button" aria-expanded="false" aria-controls="msub-s">Services %s</button><ul class="mnav-sub" id="msub-s"><li><a href="/services">All services</a></li>%s</ul></li>'
           '<li><button class="mnav-acc" type="button" aria-expanded="false" aria-controls="msub-i">Industries %s</button><ul class="mnav-sub" id="msub-i"><li><a href="/industries">All industries</a></li>%s</ul></li>'
           '<li><a href="/technologies">Technologies</a></li><li><a href="/capabilities">Technical Capabilities</a></li><li><a href="/projects">Projects</a></li><li><a href="/contact">Contact</a></li>') % (
        ic('chev'), svc_sub, ic('chev'), ind_sub)
    return ('<a class="skip" href="#main">Skip to main content</a>'
            '<header class="site-header"><div class="wrap hdr">%s'
            '<nav class="nav" aria-label="Primary"><ul>%s</ul><a class="btn btn-primary hdr-cta" href="/start-a-project">Start a Project</a></nav>'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu">%s</button></div>%s%s</header>'
            '<div class="mnav" id="mnav" role="dialog" aria-modal="true" aria-label="Menu"><div class="wrap mnav-top">%s<button class="menu-btn mnav-close" type="button" aria-label="Close menu" style="display:inline-flex">%s</button></div>'
            '<nav class="wrap" aria-label="Mobile"><ul class="mnav-list">%s</ul></nav>'
            '<div class="wrap mnav-foot"><a class="btn btn-primary" href="/start-a-project">Start a Project</a>'
            '<a class="btn btn-secondary" href="tel:%s">%s Call %s</a><a class="btn btn-secondary" href="%s" target="_blank" rel="noopener">%s WhatsApp</a>%s</div></div>') % (
        brand(), ''.join(lis), ic('menu'), mega('services'), mega('industries'), brand(), ic('close'), mob, TEL, ic('phone'), PHONE, WA, ic('wa'),
        mail_link('%s Email us' % ic('mail'), 'btn btn-secondary'))

def footer(illustrative=False):
    svc = ''.join('<li><a href="%s">%s</a></li>' % (link_svc(s['n']), E(s['title'])) for s in SERVICES)
    ind = ''.join('<li><a href="/industries/%s">%s</a></li>' % (i['slug'], E(i['title'])) for i in INDUSTRIES)
    comp = ''.join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in [('About Us', '/about'), ('Technologies', '/technologies'),
                   ('Technical Capabilities', '/capabilities'), ('Projects', '/projects'), ('Contact', '/contact'), ('Start a Project', '/start-a-project')])
    disc = ' Molecule models are illustrative.' if illustrative else ''
    return ('<footer class="site-footer"><div class="wrap"><div class="fgrid">'
            '<div class="fbrand">%s<p class="fpos">%s</p><p>Chemical research and process engineering: from characterisation and reverse engineering to SOPs and pilot-plant designs.</p>'
            '<div class="fpartner"><h2>%s</h2>%s</div></div>'
            '<div><h2>Services</h2><ul>%s</ul></div><div><h2>Industries</h2><ul>%s</ul></div><div><h2>Company</h2><ul>%s</ul></div>'
            '<div><h2>Contact</h2><address><p>%s<br>%s</p><p>%s<br><a href="%s" target="_blank" rel="noopener">WhatsApp</a></p></address></div>'
            '</div><div class="fbase"><span>© %d %s. CIN %s. GSTIN %s. Registered office: %s.%s</span><span>%s</span></div></div></footer>') % (
        brand('brand fb'), POSITIONING, PARTNER['role'], partner_badge(), svc, ind, comp, LEGAL, '<br>'.join(ADDRESS), '<br>'.join(phone_lines() + email_lines()), WA,
        YEAR, LEGAL, CIN, GSTIN, ', '.join(REG_OFFICE), disc, POSITIONING)

def phone_lines(icon=False):
    """One 'number (name)' line per person with a phone, in TEAM order."""
    return ['<a href="tel:%s">%s%s</a> (%s)' % (tel_of(p['phone']), ic('phone') + ' ' if icon else '', p['phone'], E(p['name']))
            for p in TEAM if p.get('phone')]

def email_lines(icon=False):
    """One 'address (name)' line per person with a confirmed email, in TEAM order."""
    return ['%s%s (%s)' % (ic('mail') + ' ' if icon else '', mail_link(addr=p['email']), E(p['name'])) for p in TEAM if p.get('email')]

def mail_link(label=None, cls='', addr=None):
    """Email link assembled by site.js (address split across data attributes to deter harvesting)."""
    u, d = (addr or EMAIL).split('@')
    text = label or '%s [at] %s' % (u, d)
    return '<a class="js-mail%s" data-mu="%s" data-md="%s"%s href="#">%s</a>' % (' ' + cls if cls else '', u, d, '' if label else ' data-show', text)

def cta_band(h=None, p=None, primary=None, primary_href='/start-a-project'):
    h = h or 'Have a product to decode or a process to scale?'
    p = p or 'Share a sample, a CAS number or a problem statement. We respond with a feasibility view and, where appropriate, an NDA.'
    primary = primary or 'Start a Project'
    return ('<section class="cta-band section tight"><div class="wrap"><div><h2>%s</h2><p>%s</p></div><div class="btns">'
            '<a class="btn btn-primary" href="%s">%s</a><a class="btn btn-secondary" href="/start-a-project?nda=yes">Request an NDA first</a>'
            '<a class="btn-text wa-link" href="%s" target="_blank" rel="noopener">Chat on WhatsApp</a></div></div></section>') % (E(h), E(p), primary_href, E(primary), WA)

def crumbs(items):
    lis = []
    for k, (t, h) in enumerate(items):
        if k == len(items) - 1:
            lis.append('<li><span aria-current="page">%s</span></li>' % E(t))
        else:
            lis.append('<li><a href="%s">%s</a></li>' % (h, E(t)))
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>%s</ol></nav>' % ''.join(lis)

def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        dict({'@type': 'ListItem', 'position': k + 1, 'name': t}, **({'item': SITE_URL + h} if SITE_URL else {})) for k, (t, h) in enumerate(items)]}

ORG_LD = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Sumacom', 'legalName': LEGAL, 'slogan': POSITIONING,
          'telephone': PHONE, 'email': EMAIL, 'taxID': GSTIN, 'foundingDate': '2024-04-23',
          'identifier': {'@type': 'PropertyValue', 'propertyID': 'CIN', 'value': CIN},
          'address': {'@type': 'PostalAddress', 'streetAddress': ADDRESS[0], 'addressLocality': 'Gandhinagar', 'addressRegion': 'Gujarat',
                      'postalCode': '382355', 'addressCountry': 'IN'},
          'founder': [{'@type': 'Person', 'name': p['name']} for p in TEAM]}

def hero_page(eyebrow, h1, lede, crumb_items, extra=''):
    return ('<section class="hero page"><div class="wrap">%s<p class="eyebrow">%s</p><h1>%s</h1>%s%s</div></section>') % (
        crumbs(crumb_items) if crumb_items else '', E(eyebrow), E(h1), '<p class="lede">%s</p>' % E(lede) if lede else '', extra)

PAGES = []

def relativise(doc, path):
    """Turn root paths (href="/x", src="/x") into paths relative to the page, so pages work
    opened from disk, on any local server and on Vercel. Page links stay extension-less for
    clean URLs; site.js appends .html when the site is browsed as files."""
    depth = path.strip('/').count('/')
    prefix = '../' * depth
    def sub(m):
        rest = m.group(2)
        if rest == '' or rest[0] in '?#':
            target = (prefix or './') + rest
        else:
            target = prefix + rest
        return '%s="%s"' % (m.group(1), target)
    return re.sub(r'\b(href|src)="/(?!/)([^"]*)"', sub, doc)

def page(path, title, desc, body, cur='', ld=None, illustrative=False, scripts=(), noindex=False):
    lds = [ORG_LD] + (ld or [])
    canon = ('<link rel="canonical" href="%s%s">' % (SITE_URL, '' if path == '/' else path)) if SITE_URL and not noindex else ''
    doc = ('<!DOCTYPE html>\n<html lang="en-IN" class="no-js"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width, initial-scale=1">'
           '<title>%s</title><meta name="description" content="%s">%s%s'
           '<meta name="theme-color" content="#0B1F3A"><meta property="og:type" content="website"><meta property="og:site_name" content="Sumacom">'
           '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:locale" content="en_IN">'
           '<meta name="twitter:card" content="summary">'
           '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
           '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@500&display=swap">'
           '<link rel="stylesheet" href="/assets/css/site.css">%s</head><body>%s%s<main id="main" tabindex="-1">%s</main>%s'
           '<script src="/assets/js/site.js" defer></script>%s</body></html>\n') % (
        E(title), E(desc), canon, '<meta name="robots" content="noindex">' if noindex else '', E(title), E(desc),
        ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False).replace('</', '<\\/') for x in lds),
        sprite(), header(cur), body, footer(illustrative), ''.join('<script src="%s" defer></script>' % s for s in scripts))
    if path != '/404':
        doc = relativise(doc, path)
    out = os.path.join(ROOT, 'index.html' if path == '/' else path.strip('/') + '.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf8', newline='\n') as f:
        f.write(doc)
    if not noindex:
        PAGES.append(path)

# ---------------------------------------------------------------- components
def sec_head(eyebrow, h2, p=None, right=''):
    inner = '<p class="eyebrow">%s</p><h2>%s</h2>%s' % (E(eyebrow), E(h2), '<p class="lede">%s</p>' % E(p) if p else '')
    if right:
        return '<div class="sec-head row"><div>%s</div>%s</div>' % (inner, right)
    return '<div class="sec-head">%s</div>' % inner

def service_card(s, full=False):
    tags = ''.join('<li>%s</li>' % E(t) for t in s['tags'])
    text = s['summary'] if full else s['card']
    return ('<a class="card svc rv" href="%s"><span class="ib">%s</span><span class="card-num">%s</span><h3>%s</h3><p>%s</p><ul class="tags">%s</ul>'
            '<span class="btn-text">Explore service</span></a>') % (link_svc(s['n']), ic(s['icon']), s['n'], E(s['title']), E(text), tags)

def industry_card(i):
    tags = ''.join('<li>%s</li>' % E(t) for t in i['tile'])
    return ('<a class="card ind rv" href="/industries/%s"><span class="ib">%s</span><h3>%s</h3><ul class="tags">%s</ul><span class="btn-text">View industry</span></a>') % (
        i['slug'], ic(i['icon']), E(i['title']), tags)

def project_card(p, filt=False):
    inds = ' · '.join(IND[x]['title'] for x in p['ind'])
    svcs = ''.join('<li><a href="%s">%s %s</a></li>' % (link_svc(n), n, E(SVC[n]['short'])) for n in p['svc'])
    attrs = ' data-proj data-ind="%s" data-svc="%s"' % (' '.join(p['ind']), ' '.join(p['svc'])) if filt else ''
    prob = '<p><strong>Problem.</strong> %s</p>' % E(p['problem']) if p.get('problem') else ''
    return ('<article class="card proj rv"%s><div class="meta"><span>%s</span><span>%d</span></div><h3>%s</h3><p class="client">%s</p>%s<p>%s</p>'
            '<dl><div><dt>Scale</dt><dd>%s</dd></div><div><dt>Deliverables</dt><dd>%s</dd></div></dl><ul class="svc-links">%s</ul></article>') % (
        attrs, E(inds), p['year'], E(p['title']), E(p['client']), prob, E(p['overview']), E(p['scale']), E('; '.join(p['deliverables'])), svcs)

def diagram(key, hid=None):
    d = DIAGRAMS[key]
    hid = hid or key
    nodes, infos = [], []
    for k, (t, scale, bullets) in enumerate(d['nodes']):
        nodes.append('<li><button class="node" type="button" aria-controls="%s-i%d" aria-pressed="false"><span class="n">%02d</span><strong>%s</strong>%s</button></li>' % (
            hid, k, k + 1, E(t), '<small>%s</small>' % E(scale) if scale else ''))
        infos.append('<div class="node-info" id="%s-i%d" role="region" aria-label="%s"><h4>%02d %s%s</h4><ul class="list-dash">%s</ul></div>' % (
            hid, k, E(t), k + 1, E(t), ' · <span class="mono">%s</span>' % E(scale) if scale else '', ''.join('<li>%s</li>' % E(b) for b in bullets)))
    rec = ''
    if d.get('recycle'):
        rec = ('<div class="recycle" aria-hidden="true"><svg viewBox="0 0 1000 26" preserveAspectRatio="none"><path d="M985 0 V18 H15 V0" fill="none" stroke="#0F7C80" stroke-width="1.5" stroke-dasharray="6 5" vector-effect="non-scaling-stroke"/>'
               '<path d="M9 8 L15 0 L21 8" fill="none" stroke="#0F7C80" stroke-width="1.5" vector-effect="non-scaling-stroke"/></svg></div>'
               '<p class="recycle-l">Recycle streams returned to feed preparation</p>')
    s = SVC[d['svc']]
    return ('<figure class="diagram rv" id="%s"><div class="diagram-head"><h3>%s</h3><span class="ill">Generalised workflow</span></div>'
            '<ol class="flow" aria-label="%s stages">%s</ol>%s%s<figcaption class="note">%s Select a stage to see its activities. Related service: <a href="%s">%s</a>.</figcaption></figure>') % (
        hid, E(d['title']), E(d['title']), ''.join(nodes), rec, ''.join(infos), E(d['caption']), link_svc(s['n']), E(s['title']))

def method_block(dark=True):
    steps, details = [], []
    for k, (t, p, gate, ins, acts, outs) in enumerate(METHOD):
        steps.append('<li class="mstep"%s><button type="button" aria-pressed="%s" aria-controls="md%d"><span class="dot">%02d</span><h3>%s</h3><p>%s</p></button><p class="gate-t">%s %s</p></li>' % (
            ' data-on' if k == 0 else '', 'true' if k == 0 else 'false', k, k + 1, E(t), E(p), ic('gate', 'ic gi'), ('Gate: ' if k < 3 else '') + E(gate)))
        col = lambda h, xs: '<div><h4>%s</h4><ul class="list-check">%s</ul></div>' % (h, ''.join('<li>%s</li>' % E(x) for x in xs))
        details.append('<div class="mdetail" id="md%d" data-mdetail role="region" aria-label="%s details">%s%s%s</div>' % (
            k, E(t), col('Inputs', ins), col('Activities', acts), col('Deliverables', outs)))
    return '<ol class="method">%s</ol>%s' % (''.join(steps), ''.join(details))

def cap_tabs(prefix='cap'):
    tabs, panels = [], []
    for k, (key, title, items) in enumerate(CAP_TABS):
        tabs.append('<button role="tab" id="%s-t-%s" aria-controls="%s-p-%s" aria-selected="%s" tabindex="%d">%s</button>' % (
            prefix, key, prefix, key, 'true' if k == 0 else 'false', 0 if k == 0 else -1, E(title)))
        if items is None:
            rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in TECHNIQUES)
            body = '<p>%s</p><table class="cap-table"><thead><tr><th scope="col">Technique</th><th scope="col">Purpose</th></tr></thead><tbody>%s</tbody></table>' % (E(TECH_NOTE), rows)
        else:
            rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in items)
            body = '<table class="cap-table"><thead><tr><th scope="col">Capability</th><th scope="col">Description</th></tr></thead><tbody>%s</tbody></table>' % rows
        panels.append('<div role="tabpanel" id="%s-p-%s" aria-labelledby="%s-t-%s" tabindex="0"><button class="tab-acc" type="button" aria-expanded="false" aria-controls="%s-b-%s">%s</button><div class="tab-body" id="%s-b-%s">%s</div></div>' % (
            prefix, key, prefix, key, prefix, key, E(title), prefix, key, body))
    return '<div class="tabs"><div role="tablist" aria-label="Capability categories">%s</div>%s</div>' % (''.join(tabs), ''.join(panels))

def person_cards(full=False):
    out = []
    for p in TEAM:
        extra = '<p><a href="tel:%s">%s %s</a></p>' % (tel_of(p['phone']), ic('phone'), p['phone']) if p.get('phone') else ''
        if p.get('email'):
            extra += '<p>%s %s</p>' % (ic('mail'), mail_link(addr=p['email']))
        out.append('<article class="person rv"><img src="/assets/team/%s" alt="Portrait of %s" width="640" height="800" loading="lazy"><div><h3>%s</h3><p class="role">%s</p><p>%s</p>%s</div></article>' % (
            p['photo'], E(p['name']), E(p['name']), E(p['role'] if p['role'] == p['discipline'] else p['role'] + ' · ' + p['discipline']), E(p['summary']), extra))
    return '<div class="lead">%s</div>' % ''.join(out)

def products_index():
    rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in PRODUCTS)
    return '<div class="tscroll"><table class="cap-table"><thead><tr><th scope="col">Product or process</th><th scope="col">Industry</th></tr></thead><tbody>%s</tbody></table></div>' % rows

# ---------------------------------------------------------------- pages
def build_home():
    mols = json.loads(rd('mols.json'))
    chips = ''.join('<button type="button" data-mol="%d" aria-pressed="%s" aria-label="Show %s">%d</button>' % (k, 'true' if k == 0 else 'false', E(m['name']), k + 1) for k, m in enumerate(mols))
    hero = ('<section class="hero home"><div class="wrap hero-grid"><div class="hero-text"><p class="eyebrow">CHEMICAL R&amp;D · PROCESS ENGINEERING · SCALE-UP</p>'
            '<h1>%s</h1><p class="hero-cap">%s</p><p class="lede">Sumacom is a chemical research and process engineering company. We characterise and reverse-engineer benchmark products, develop and optimise chemical processes at the bench, and translate the results into SOPs, process flow diagrams and pilot-plant designs that manufacturing teams can execute.</p>'
            '<div class="btns"><a class="btn btn-primary" href="/start-a-project">Discuss Your Project</a><a class="btn btn-secondary" href="/services">Explore Our Capabilities</a></div>'
            '<p class="hero-call">%s <a href="tel:%s">Call %s</a></p></div>'
            '<div class="mol"><canvas id="molCanvas" role="img" aria-label="Illustrative 3D molecule model. Drag to rotate."></canvas><span class="mol-ill">Illustrative model</span>'
            '<p class="mol-tag"><b id="molName">%s</b><br><span id="molFormula">%s · %s g/mol</span></p><div class="mol-chips" role="group" aria-label="Choose a molecule">%s</div></div></div></section>') % (
        SUPPORTING, CAPLINE, ic('phone'), TEL, PHONE, E(mols[0]['name']), mols[0]['formula'], mols[0]['mw'], chips)
    cred = ('<section class="cred" aria-label="Headline figures"><div class="wrap"><ul>'
            '<li><b>20+</b><span>Products and processes worked on</span></li><li><b>12</b><span>Clients since 2025</span></li>'
            '<li><b>1,000 kg</b><span>Largest pilot batch designed</span></li><li><b>1–4 months</b><span>Typical project duration</span></li></ul></div></section>')
    pillars = ''.join('<a class="card pillar rv" href="%s"><span class="ib">%s</span><span class="card-num">%02d</span><h3>%s</h3><p>%s</p></a>' % (h, ic(i), k + 1, E(t), E(d)) for k, (i, t, d, h) in enumerate(PILLARS))
    s_c = ('<section class="section" id="capabilities-overview"><div class="wrap">%s<div class="grid g4 pillars">%s</div><p class="more"><a class="btn-text" href="/services">View all services</a></p></div></section>') % (
        sec_head('Core capabilities', 'Four disciplines. One continuous path to production.', 'Sumacom combines chemistry and chemical engineering so that a product or process moves from investigation to plant without changing hands.'), pillars)
    engage = ('<div class="engage" id="engagement"><div>%s<div><h3>Decode &amp; Diagnose</h3><p>Typically 1 to 4 months</p></div></div>'
              '<div>%s<div><h3>Develop &amp; Scale</h3><p>Fixed fee, paid by milestone</p></div></div></div>') % (ic('search', 'ic ib'), ic('reactor', 'ic ib'))
    s_d = '<section class="section off" id="services"><div class="wrap">%s<div class="grid g3">%s</div>%s</div></section>' % (
        sec_head('Services', 'Six services across the product and process lifecycle.', right='<a class="btn btn-secondary" href="/services">Explore services</a>'),
        ''.join(service_card(s) for s in SERVICES), engage)
    s_e = ('<section class="section" id="industries"><div class="wrap">%s<div class="grid g3">%s'
           '<a class="card ind other rv" href="/start-a-project"><span class="ib">%s</span><h3>Not on this list?</h3><p>Tell us about your product.</p><span class="btn-text">Start a Project</span></a></div></div></section>') % (
        sec_head('Industries', 'Where our chemistry ends up.'), ''.join(industry_card(i) for i in INDUSTRIES), ic('flask'))
    feats = [p for p in PROJECTS if p['featured']]
    s_f = '<section class="section off" id="work"><div class="wrap">%s<div class="grid g3">%s</div></div></section>' % (
        sec_head('Projects', 'Selected technical work.', 'Client names are shown only with permission.', right='<a class="btn btn-secondary" href="/projects">View all projects</a>'),
        ''.join(project_card(p) for p in feats))
    s_g = '<section class="section" id="technical"><div class="wrap">%s%s<p class="more"><a class="btn-text" href="/capabilities">See full capability matrix</a></p></div></section>' % (
        sec_head('Technical capabilities', 'Analysis, synthesis, separation and scale-up.'), cap_tabs('hcap'))
    s_h = ('<section class="section navy" id="process"><div class="wrap">%s%s<p class="heritage">%s</p><div class="btns"><a class="btn btn-primary" href="/start-a-project?nda=yes">Start with an NDA</a></div></div></section>') % (
        sec_head('How we work', 'Four steps. Three gates. Nothing moves until the gate ahead is cleared.'), method_block(), HERITAGE)
    why = ''.join('<div class="why rv"><span class="ib">%s</span><div><h3>%s</h3><p>%s</p><a class="btn-text" href="%s">%s</a></div></div>' % (ic(i), E(t), E(d), h, E(l)) for i, t, d, h, l in WHY)
    s_i = ('<section class="section" id="why"><div class="wrap why-wrap"><div class="why-head"><p class="eyebrow">Why Sumacom</p><h2>Chemistry and engineering under one roof.</h2>'
           '<p class="lede">Manufacturers bring us an imported product they want to make locally, a process that is not performing, or a chemical they want to start producing. One team takes it from the first spectrum to the pilot batch.</p></div><div class="why-grid">%s</div></div></section>') % why
    s_j = '<section class="section off" id="leadership"><div class="wrap">%s%s<p class="more"><a class="btn-text" href="/about">About Sumacom</a></p></div></section>' % (
        sec_head('Leadership', 'The people behind the work.'), person_cards())
    body = hero + cred + s_c + s_d + s_e + s_f + s_g + s_h + s_i + s_j + cta_band()
    page('/', 'Sumacom | Chemical R&D, Reverse Engineering & Scale-up',
         'Chemical R&D and process engineering company in Gandhinagar. Reverse engineering, process development, pilot-plant design and scale-up for industry.',
         body, cur='/', illustrative=True, scripts=['/assets/js/molecule.js'])

def build_services():
    rows = [('Typical duration', 'Typically 1 to 4 months', 'Fixed fee, paid by milestone'),
            ('Purpose', 'Find out what a product is made of, or why a process is going wrong.', 'Turn a target product into a process your plant can run, with the documents to run it.'),
            ('Typical work', 'Reverse engineering of benchmark products; chemical characterisation (FTIR, GC-MS, particle size); root-cause analysis of quality complaints; patent and literature analysis; application and market studies',
             'Laboratory process development and optimisation; new formulations; SOPs for 100 g to 5 kg batches; pilot-plant design; cost analysis and pilot trial support at your plant'),
            ('What you receive', 'Characterisation data and a findings report', 'SOP, process flow diagram, mass balance, cost analysis')]
    table = '<div class="tscroll"><table class="cap-table cmp"><thead><tr><th scope="col"><span class="sr-only">Item</span></th><th scope="col">Decode &amp; Diagnose</th><th scope="col">Develop &amp; Scale</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(
        '<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (E(a), E(b), E(c)) for a, b, c in rows)
    life = ('<figure class="life rv" aria-labelledby="life-cap"><ol class="life-row">'
            '<li><b>Decode</b><span>01 Characterisation &amp; Reverse Engineering</span></li><li><b>Develop</b><span>02 Product Development &amp; Formulation<br>03 Chemical Process Development</span></li>'
            '<li><b>Engineer</b><span>04 Process Engineering &amp; Scale-up</span></li><li><b>Optimise</b><span>05 Industrial Process Optimisation</span></li></ol>'
            '<p class="life-bar"><b>Across all stages</b> 06 Technical Intelligence &amp; Feasibility Studies</p><figcaption id="life-cap" class="note">How the six services connect.</figcaption></figure>')
    dl = ['Characterisation data', 'Findings report', 'Standard operating procedure (SOP)', 'Process flow diagram (PFD)', 'Mass balance', 'Equipment list', 'Cost analysis', 'Techno-economic analysis (TEA)']
    dls = ''.join('<li>%s<span>%s</span></li>' % (ic('doc'), E(x)) for x in dl)
    body = (hero_page('Services', 'Services', 'Six services covering the full path from a benchmark sample to a running pilot batch.', [('Home', '/'), ('Services', '/services')])
            + '<section class="section"><div class="wrap"><div class="grid g3">%s</div></div></section>' % ''.join(service_card(s, True) for s in SERVICES)
            + '<section class="section off" id="engagement"><div class="wrap">%s%s</div></section>' % (sec_head('Engagement models', 'Two ways to work with us.'), table)
            + '<section class="section"><div class="wrap">%s%s</div></section>' % (sec_head('Lifecycle', 'Decode, develop, engineer, optimise.', 'Technical intelligence supports every stage.'), life)
            + '<section class="section off"><div class="wrap">%s<ul class="dl-grid">%s</ul></div></section>' % (sec_head('Deliverables', 'Documents a plant team can use.'), dls)
            + cta_band())
    page('/services', 'Chemical R&D and Process Engineering Services | Sumacom',
         'Six services from characterisation and reverse engineering to process development, scale-up, optimisation and techno-economic studies.',
         body, cur='/services', ld=[crumbs_ld([('Home', '/'), ('Services', '/services')])])

def build_service(s):
    path = link_svc(s['n'])
    cr = [('Home', '/'), ('Services', '/services'), (s['title'], path)]
    ex = '<div class="btns"><a class="btn btn-primary" href="%s">Discuss this service</a></div>' % sp_link(service=s['slug'])
    hero = hero_page('Service ' + s['n'], s['title'], s['summary'], cr, ex)
    probs = '<ul class="list-check">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in s['problems'])
    scope = '<ul class="scope">%s</ul>' % ''.join('<li><strong>%s</strong>%s</li>' % (E(a), '<span>%s</span>' % E(b) if b else '') for a, b in s['scope'])
    approach = diagram(s['diagram'], 'dg') if s['diagram'] else ''
    tech = ''
    if s['techniques']:
        tech = '<div class="block"><h2>Techniques and tools</h2><p>%s</p><ul class="links-row techs">%s</ul><p><a class="btn-text" href="/capabilities">Full capability matrix</a></p></div>' % (
            E(TECH_NOTE), ''.join('<li><span>%s</span></li>' % E(a) for a, _ in TECHNIQUES))
    dl = '<ul class="list-check">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in s['deliverables'])
    inputs = '<ul class="list-dash">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in s['inputs'])
    inds = '<ul class="links-row">%s</ul>' % ''.join('<li><a href="/industries/%s">%s</a></li>' % (x, E(IND[x]['title'])) for x in s['industries'])
    rel = [p for p in PROJECTS if s['n'] in p['svc']][:3]
    relh = '<section class="section off"><div class="wrap">%s<div class="grid g3">%s</div><p class="more"><a class="btn-text" href="/projects?service=%s">All related projects</a></p></div></section>' % (
        sec_head('Related projects', 'Evidence from delivered work.'), ''.join(project_card(p) for p in rel), s['n']) if rel else ''
    aside = ('<aside class="aside"><h3>At a glance</h3><dl class="kv one"><div><dt>Engagement model</dt><dd>%s</dd></div><div><dt>Service</dt><dd>%s of 06</dd></div></dl>'
             '<a class="btn btn-primary" href="%s">%s</a><a class="btn btn-secondary" href="tel:%s">Call %s</a></aside>') % (
        E(s['model']), s['n'], sp_link(service=s['slug']), E(s['cta_b']), TEL, PHONE)
    main = ('<div><div class="block"><h2>Problems we solve</h2>%s</div><div class="block"><h2>Scope of service</h2>%s</div>%s'
            '<div class="block"><h2>Deliverables</h2>%s</div><div class="block"><h2>What to send us</h2>%s</div><div class="block"><h2>Industries</h2>%s</div></div>') % (
        probs, scope, tech, dl, inputs, inds)
    appr = '<section class="section off"><div class="wrap">%s%s</div></section>' % (sec_head('Approach', 'How the work progresses.'), approach) if approach else ''
    body = hero + '<section class="section"><div class="wrap two">%s%s</div></section>' % (main, aside) + appr + relh + cta_band(s['cta_h'], None, s['cta_b'], sp_link(service=s['slug']))
    ld = [crumbs_ld(cr), {'@context': 'https://schema.org', '@type': 'Service', 'name': s['title'], 'description': s['summary'],
                          'serviceType': s['title'], 'provider': {'@type': 'Organization', 'name': 'Sumacom', 'legalName': LEGAL}, 'areaServed': 'IN'}]
    page(path, s['meta_t'], s['meta_d'], body, cur='/services', ld=ld)

def build_industries():
    cr = [('Home', '/'), ('Industries', '/industries')]
    body = (hero_page('Industries', 'Industries', 'Where our chemistry ends up: six sectors, each with products and processes we have worked on.', cr)
            + ('<section class="section"><div class="wrap"><div class="grid g3">%s<a class="card ind other rv" href="/start-a-project"><span class="ib">%s</span><h3>Not on this list?</h3><p>Tell us about your product.</p><span class="btn-text">Start a Project</span></a></div></div></section>') % (
                ''.join(industry_card(i) for i in INDUSTRIES), ic('flask'))
            + cta_band())
    page('/industries', 'Industries We Serve | Sumacom Chemical R&D',
         'Polymers, specialty and fine chemicals, battery materials, dyes and pigments, inorganic chemicals and sustainable bio-based technologies.',
         body, cur='/industries', ld=[crumbs_ld(cr)])

def build_industry(i):
    path = '/industries/' + i['slug']
    cr = [('Home', '/'), ('Industries', '/industries'), (i['title'], path)]
    ex = '<div class="btns"><a class="btn btn-primary" href="%s">Discuss a project</a></div>' % sp_link(industry=i['slug'])
    hero = hero_page('Industry', i['title'], i['overview'], cr, ex)
    ch = '<ul class="list-check">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in i['challenges'])
    apps = '<ul class="tags big">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in i['apps'])
    svcs = ''.join(service_card(SVC[n]) for n in i['services'])
    rel = [p for p in PROJECTS if i['slug'] in p['ind']]
    relh = '<section class="section off"><div class="wrap">%s<div class="grid g3">%s</div></div></section>' % (
        sec_head('Projects', 'Selected work in this sector.'), ''.join(project_card(p) for p in rel)) if rel else ''
    extra = diagram('d4', 'dg') if i['slug'] == 'sustainable-bio-based' else ''
    body = (hero + '<section class="section"><div class="wrap two"><div><div class="block"><h2>Technical challenges</h2><p class="note">General challenges in this sector; they are not claims about specific clients.</p>%s</div>'
            '<div class="block"><h2>Representative applications</h2>%s</div></div><aside class="aside"><h3>%s</h3><a class="btn btn-primary" href="%s">Start a Project</a><a class="btn btn-secondary" href="tel:%s">Call %s</a></aside></div></section>') % (
        ch, apps, E(i['cta']), sp_link(industry=i['slug']), TEL, PHONE)
    body += '<section class="section%s"><div class="wrap">%s<div class="grid g3">%s</div></div></section>' % ('' if not rel else '', sec_head('How Sumacom helps', 'Relevant services.'), svcs)
    if extra:
        body += '<section class="section"><div class="wrap">%s</div></section>' % extra
    body += relh + cta_band(i['cta'], None, 'Start a Project', sp_link(industry=i['slug']))
    page(path, '%s | Chemical R&D and Scale-up | Sumacom' % i['title'], i['overview'][:155].rsplit(' ', 1)[0] + '.' if len(i['overview']) > 158 else i['overview'],
         body, cur='/industries', ld=[crumbs_ld(cr)])

def build_projects():
    cr = [('Home', '/'), ('Projects', '/projects')]
    io = ''.join('<option value="%s">%s</option>' % (i['slug'], E(i['title'])) for i in INDUSTRIES)
    so = ''.join('<option value="%s">%s %s</option>' % (s['n'], s['n'], E(s['title'])) for s in SERVICES)
    filters = ('<form class="filters" id="projFilters" role="search" aria-label="Filter projects" onsubmit="return false">'
               '<label for="fInd">Industry<select id="fInd"><option value="">All industries</option>%s</select></label>'
               '<label for="fSvc">Service<select id="fSvc"><option value="">All services</option>%s</select></label>'
               '<button class="btn btn-secondary" type="button" id="fReset">Clear filters</button></form>'
               '<p class="count" id="projCount" role="status" aria-live="polite">Showing %d of %d projects</p>') % (io, so, len(PROJECTS), len(PROJECTS))
    cards = ''.join(project_card(p, True) for p in sorted(PROJECTS, key=lambda p: -p['year']))
    body = (hero_page('Projects', 'Projects and Case Studies', 'Selected projects from 2025 onwards. Client names are shown only with permission.', cr)
            + '<section class="section"><div class="wrap">%s<div class="grid g3">%s</div><p class="empty" id="projEmpty" hidden>No projects match these filters. <a href="/start-a-project">Tell us about yours.</a></p></div></section>' % (filters, cards)
            + '<section class="section off"><div class="wrap">%s%s</div></section>' % (sec_head('Products and processes', 'What we have worked on.', 'The products and processes behind our project work, by industry.'), products_index())
            + cta_band('Have a similar project?', None, 'Discuss a similar project'))
    page('/projects', 'Chemical R&D Projects & Case Studies | Sumacom',
         'Selected projects in reverse engineering, process development and pilot-plant design across polymers, pigments, battery and inorganic materials.',
         body, cur='/projects', ld=[crumbs_ld(cr)])

def build_capabilities():
    cr = [('Home', '/'), ('Technical Capabilities', '/capabilities')]
    secs = []
    for key, title, items in CAP_TABS:
        if items is None:
            rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in TECHNIQUES)
            secs.append('<section class="block" id="%s"><h2>A. %s</h2><p>%s</p><div class="tscroll"><table class="cap-table"><thead><tr><th scope="col">Technique</th><th scope="col">Purpose</th></tr></thead><tbody>%s</tbody></table></div></section>' % (key, E(title), E(TECH_NOTE), rows))
        else:
            letter = 'BCD'[[c[0] for c in CAP_TABS].index(key) - 1]
            rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in items)
            secs.append('<section class="block" id="%s"><h2>%s. %s</h2><div class="tscroll"><table class="cap-table"><thead><tr><th scope="col">Capability</th><th scope="col">Description</th></tr></thead><tbody>%s</tbody></table></div></section>' % (key, letter, E(title), rows))
    toc = '<nav class="toc" aria-label="On this page"><p class="eyebrow">On this page</p><ul>%s<li><a href="#evidence">Evidence-backed reporting</a></li></ul></nav>' % ''.join('<li><a href="#%s">%s</a></li>' % (k, E(t)) for k, t, _ in CAP_TABS)
    ev = ('<section class="block" id="evidence"><h2>Every finding comes with its data.</h2><p>Our reports include the spectra, chromatograms and particle-size data behind each finding, so your team can check the work instead of taking our word for it.</p></section>')
    body = (hero_page('Technical capabilities', 'Technical Capabilities', 'Analysis, synthesis, separation and scale-up.', cr)
            + '<section class="section"><div class="wrap side">%s<div>%s%s</div></div></section>' % (toc, ''.join(secs), ev) + cta_band())
    page('/capabilities', 'Technical Capabilities: Analysis, Synthesis & Scale-up | Sumacom',
         'Characterisation, synthesis and reaction engineering, separation and purification, and process engineering capabilities for chemical R&D and scale-up.',
         body, cur='/capabilities', ld=[crumbs_ld(cr)])

def fbc_section():
    blocks = [('Air handling', ['Ambient air intake', 'Filtration and dehumidification', 'Supply fan / blower']),
              ('Air heating', ['Inlet air heater', 'Temperature control loop', 'Air distributor plate']),
              ('Coating liquid', ['Solution / dispersion tank', 'Metering pump', 'Two-fluid atomising nozzle']),
              ('Product chamber', ['Fluidised particle bed', 'Top / bottom / tangential spray', 'Wurster insert (if used)']),
              ('Exhaust filtration', ['Bag or cartridge filters', 'Filter pulse cleaning', 'Fines return / disposal']),
              ('Exhaust and control', ['Exhaust fan, solvent recovery', 'Outlet temperature and RH', 'PLC / SCADA batch records'])]
    sch = '<figure class="diagram fbc"><div class="diagram-head"><h3>Fluidised-bed coating: process block schematic</h3><span class="ill">Explanatory schematic</span></div><ol class="fbc-grid">%s</ol><figcaption class="note">Air path: 01 → 02 → 04 → 05 → 06. Liquid path: 03 → 04. Explanatory schematic only; no equipment ownership by Sumacom is implied.</figcaption></figure>' % ''.join(
        '<li><h4><span class="mono">%02d</span> %s</h4><ul class="list-dash">%s</ul></li>' % (k + 1, E(t), ''.join('<li>%s</li>' % E(b) for b in bs)) for k, (t, bs) in enumerate(blocks))
    conf = [('Top spray', 'Nozzle above the bed, spraying counter-current to the air flow.', 'Granulation, taste masking, hot-melt coating.'),
            ('Bottom spray (Wurster)', 'Nozzle at the base inside a partition column; particles circulate through a defined spray zone.', 'Functional film coating, controlled-release, uniform thin films.'),
            ('Tangential spray (rotor)', 'Rotating disc creates a spiral particle motion; nozzle sprays tangentially.', 'Pellet layering, high-load coatings.')]
    params = [('Inlet air temperature', 'Drying rate, product temperature, risk of agglomeration or spray drying.'),
              ('Air flow / fluidisation velocity', 'Bed movement, particle circulation and attrition.'),
              ('Spray rate', 'Coating rate; excessive rate causes agglomeration.'),
              ('Atomisation air pressure', 'Droplet size and coating uniformity.'),
              ('Product (bed) temperature', 'Film formation and drying; key control variable.'),
              ('Outlet air temperature and humidity', 'Indicator of drying balance.'),
              ('Batch size and particle size distribution', 'Fluidisation behaviour and surface area to be coated.'),
              ('Coating liquid solids content and viscosity', 'Sprayability and coating time.')]
    apps = ['Fertiliser and agrochemical granules (controlled release).', 'Specialty chemical and catalyst particles.', 'Food ingredients and encapsulated actives.',
            'Pharmaceutical pellets and granules.', 'Battery and energy material particles (surface coatings).']
    scale = ['Maintaining equivalent fluidisation and particle circulation time through the spray zone.', 'Scaling spray rate with air flow and drying capacity (thermodynamic similarity).',
             'Nozzle number and droplet size consistency at larger scale.', 'Filter area and fines handling.', 'Batch-to-batch coating weight and uniformity verification.',
             'Explosion protection and solvent handling where organic solvents are used.']
    cost = [('Coater and product container', 'Batch size, configuration, materials of construction.'), ('Air handling unit', 'Air volume, dehumidification and heating duty.'),
            ('Spray system', 'Number of nozzles, pump type, liquid preparation vessel.'), ('Exhaust filtration and solvent recovery', 'Filter area, solvent type and recovery requirement.'),
            ('Controls and data recording', 'Automation level and batch record requirements.'), ('Installation and utilities', 'Building, utilities, ducting and commissioning.'),
            ('Operating cost', 'Energy, coating material, labour, cleaning, yield losses.')]
    t2 = lambda h1, h2, rows: '<div class="tscroll"><table class="cap-table"><thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>' % (h1, h2, ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in rows))
    t3 = '<div class="tscroll"><table class="cap-table"><thead><tr><th scope="col">Configuration</th><th scope="col">Description</th><th scope="col">Typical use</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(map(E, r)) for r in conf)
    lst = lambda xs: '<ul class="list-dash">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in xs)
    return ('<h3>Working principle</h3><p>Particles are suspended in an upward stream of conditioned, heated air so that the bed behaves like a fluid. A coating liquid (solution, suspension or melt) is atomised onto the moving particles; the air stream evaporates the solvent or solidifies the melt, building a uniform film layer by layer. Repeated passes through the spray zone produce a continuous coating whose thickness is controlled by spray rate, time and drying conditions.</p>'
            '%s<h3>Process configurations</h3>%s<h3>Operating parameters</h3>%s<h3>Applications</h3><p class="note">General industry applications, for explanation.</p>%s<h3>Scale-up considerations</h3>%s'
            '<h3>Engineering and equipment cost assessment framework</h3><p>The elements we assess when evaluating a fluidised-bed coating project. Figures depend on each project and are not published.</p>%s') % (
        sch, t3, t2('Parameter', 'Effect on process', params), lst(apps), lst(scale), t2('Cost element', 'Basis of assessment', cost))

def build_technologies():
    cr = [('Home', '/'), ('Technologies', '/technologies')]
    toc = '<nav class="toc" aria-label="On this page"><p class="eyebrow">Technology areas</p><ul>%s</ul></nav>' % ''.join('<li><a href="#%s">%s</a></li>' % (k, E(t)) for k, t, *_ in TECHNOLOGIES)
    secs = []
    for key, title, icon, svcs, text, points in TECHNOLOGIES:
        links = '<ul class="links-row">%s</ul>' % ''.join('<li><a href="%s">%s %s</a></li>' % (link_svc(n), n, E(SVC[n]['short'])) for n in svcs)
        if key == 'fluidised-bed-coating':
            inner = '<p>An engineering explanation of fluidised-bed coating: how it works, how it is configured and controlled, and what matters on scale-up.</p>' + fbc_section()
        elif key == 'pilot-plant-engineering':
            inner = '<p>%s</p>%s' % (E(text), diagram('d3', 'tdg3'))
        else:
            inner = '<p>%s</p><h3>Typical considerations</h3><ul class="list-check">%s</ul>' % (E(text), ''.join('<li>%s</li>' % E(x) for x in points))
        secs.append('<section class="block tech" id="%s"><div class="tech-h"><span class="ib">%s</span><h2>%s</h2></div>%s<p class="rel">Related services</p>%s</section>' % (key, ic(icon), E(title), inner, links))
    secs.insert(3, '<section class="block" id="separation-recovery">%s</section>' % diagram('d4', 'tdg4'))
    body = (hero_page('Technologies', 'Technologies and Engineering', 'The unit operations and equipment classes we design for, specify and develop processes for. This page explains engineering understanding; it does not imply that Sumacom owns this equipment.', cr)
            + '<section class="section"><div class="wrap side">%s<div>%s</div></div></section>' % (toc, ''.join(secs)) + cta_band())
    page('/technologies', 'Chemical Process Technologies & Engineering | Sumacom',
         'Reactors, filtration, crystallisation, extraction, distillation, drying, fluidised-bed coating, process control and pilot plant engineering.',
         body, cur='/technologies', ld=[crumbs_ld(cr)])

def build_about():
    cr = [('Home', '/'), ('About Us', '/about')]
    phil = [('Evidence before conclusions', 'Every finding with its data.'), ('Plant-ready output', 'Work is complete when a plant can run it.'),
            ('Confidential by default', 'NDA before technical disclosure.'), ('Stage-gated progress', 'Nothing moves until the gate ahead is cleared.')]
    ph = ''.join('<div class="card rv"><span class="card-num">%02d</span><h3>%s</h3><p>%s</p></div>' % (k + 1, E(a), E(b)) for k, (a, b) in enumerate(phil))
    body = (hero_page('About', 'About Sumacom', POSITIONING, cr)
            + ('<section class="section"><div class="wrap two"><div class="prose"><p class="eyebrow">Who we are</p><h2>A chemical research and process engineering company.</h2>'
               '<p>Sumacom Consultancy Private Limited is a chemical research and process engineering company based in Gandhinagar, Gujarat. Manufacturers bring us an imported product they want to make locally, a process that is not performing, or a chemical they want to start producing. We decode the product, prove the process at bench scale and deliver the SOPs, process flow diagrams and pilot-plant designs that a plant team can execute.</p>'
               '<p>%s</p></div><aside class="aside"><h3>Company details</h3><dl class="kv one"><div><dt>Legal name</dt><dd>%s</dd></div><div><dt>CIN</dt><dd>%s</dd></div><div><dt>Incorporated</dt><dd>%s</dd></div><div><dt>GSTIN</dt><dd>%s</dd></div>'
               '<div><dt>Operating address</dt><dd>%s</dd></div><div><dt>Registered office</dt><dd>%s</dd></div>'
               '<div><dt>Telephone</dt><dd>%s</dd></div><div><dt>Email</dt><dd>%s</dd></div></dl></aside></div></section>') % (
                E(HERITAGE), LEGAL, CIN, INCORPORATED, GSTIN, '<br>'.join(ADDRESS), '<br>'.join(REG_OFFICE), '<br>'.join(phone_lines()), '<br>'.join(email_lines()))
            + '<section class="section off"><div class="wrap">%s<div class="grid g4">%s</div></div></section>' % (sec_head('Technical philosophy', 'How we work.'), ph)
            + '<section class="section navy"><div class="wrap">%s%s</div></section>' % (sec_head('R&D approach', 'Four steps. Three gates.'), method_block())
            + '<section class="section"><div class="wrap">%s</div></section>' % diagram('d3', 'adg3')
            + '<section class="section off" id="leadership"><div class="wrap">%s%s</div></section>' % (sec_head('Leadership', 'The people behind the work.'), person_cards(True))
            + ('<section class="section" id="partners"><div class="wrap">%s<div class="partner-card rv"><a href="%s" target="_blank" rel="noopener" class="pc-logo" aria-label="%s (opens in a new tab)"><img src="%s" alt="" width="56" height="56"><span class="pw dark">Shankhya <b>Ai</b></span></a><p>%s</p><a class="btn-text" href="%s" target="_blank" rel="noopener">Visit shankhyaai.com</a></div></div></section>') % (
                sec_head('Technology partner', 'Our digital partner.'), PARTNER['url'], PARTNER['name'], PARTNER['logo'], E(PARTNER['about']), PARTNER['url'])
            + cta_band())
    persons = [dict({'@context': 'https://schema.org', '@type': 'Person', 'name': p['name'], 'jobTitle': p['role'], 'worksFor': {'@type': 'Organization', 'name': 'Sumacom'}},
                    **({'telephone': p['phone']} if p.get('phone') else {})) for p in TEAM]
    page('/about', 'About Sumacom | Chemical Research & Process Engineering',
         'Sumacom is a chemical research and process engineering company based in Gandhinagar, Gujarat, taking products and processes from the bench to the plant.',
         body, cur='/about', ld=[crumbs_ld(cr)] + persons)

def field(name, label, kind='text', req=True, hint='', auto='', extra='', msg=''):
    rid = 'f-' + name
    desc = []
    if hint: desc.append(rid + '-h')
    desc.append('err-' + name)
    reqm = '<span class="req" aria-hidden="true">*</span>' if req else '<span class="opt">(optional)</span>'
    attrs = ' data-req="%s" data-msg="%s" aria-required="true"' % (name, E(msg or 'Enter your ' + label.lower() + '.')) if req else ''
    if kind == 'textarea':
        ctl = '<textarea id="%s" name="%s" aria-describedby="%s"%s%s></textarea>' % (rid, name, ' '.join(desc), attrs, extra)
    else:
        ctl = '<input type="%s" id="%s" name="%s" aria-describedby="%s"%s%s%s>' % (kind, rid, name, ' '.join(desc), ' autocomplete="%s"' % auto if auto else '', attrs, extra)
    return '<div class="field"><label for="%s">%s %s</label>%s%s<p class="err" id="err-%s"></p></div>' % (
        rid, E(label), reqm, '<p class="hint" id="%s-h">%s</p>' % (rid, E(hint)) if hint else '', ctl, name)

def select(name, label, options, req=True, msg='', hint=''):
    rid = 'f-' + name
    opts = '<option value="">Select</option>' + ''.join('<option value="%s">%s</option>' % (v, E(t)) for v, t in options)
    attrs = ' data-req="%s" data-msg="%s" aria-required="true"' % (name, E(msg)) if req else ''
    reqm = '<span class="req" aria-hidden="true">*</span>' if req else '<span class="opt">(optional)</span>'
    return '<div class="field"><label for="%s">%s %s</label>%s<select id="%s" name="%s" aria-describedby="%serr-%s"%s>%s</select><p class="err" id="err-%s"></p></div>' % (
        rid, E(label), reqm, '<p class="hint" id="%s-h">%s</p>' % (rid, E(hint)) if hint else '', rid, name, (rid + '-h ') if hint else '', name, attrs, opts, name)

def success_box(kind):
    return ('<div class="success" hidden tabindex="-1" role="status"><h2>Your WhatsApp message is ready.</h2>'
            '<p>WhatsApp has opened in a new tab with your details filled in for Rahul Pandey (%s). Press <strong>Send</strong> in WhatsApp to deliver it.</p>'
            '<p>If WhatsApp did not open, use the button below. You can also send the same details by email to %s, or call us on <a href="tel:%s">%s</a>.</p>'
            '<div class="btns"><a class="btn btn-primary wa" href="%s" target="_blank" rel="noopener">%s Open WhatsApp</a><a class="btn btn-secondary mail" href="#">%s Send by email instead</a>'
            '<button class="btn btn-secondary again" type="button">Start a new enquiry</button></div></div>') % (
        PHONE, EMAIL_NAME, TEL, PHONE, WA, ic('wa'), ic('mail'))

ERR_SUM = '<div class="err-summary" hidden tabindex="-1" role="alert"><h2>There is a problem</h2><ul></ul></div>'

def build_start():
    cr = [('Home', '/'), ('Start a Project', '/start-a-project')]
    ind_opts = [(i['slug'], i['title']) for i in INDUSTRIES] + [('other', 'Other')]
    checks = ''.join('<label class="check"><input type="checkbox" name="service" value="%s" data-label="%s"> %s %s</label>' % (s['slug'], E(s['title']), s['n'], E(s['title'])) for s in SERVICES)
    checks += '<label class="check"><input type="checkbox" name="service" value="not-sure" data-label="Not sure yet"> Not sure yet</label>'
    nda = ''.join('<label class="check"><input type="radio" name="nda" id="f-nda-%d" value="%s"%s> %s</label>' % (k, E(v), ' data-req="nda" data-msg="Choose an NDA option."' if k == 0 else '', E(v)) for k, v in enumerate(
        ['Send me your NDA before I share details', 'We will send our NDA', 'Not required at this stage']))
    # radio "Yes" alias for ?nda=yes
    nda = nda.replace('value="Send me your NDA before I share details"', 'value="Send me your NDA before I share details" data-nda-yes')
    form = ('<form class="form" data-enquiry="project" novalidate>%s'
            '<fieldset><legend>1. Contact details</legend><div class="frow">%s%s</div><div class="frow">%s%s</div><div class="frow">%s</div></fieldset>'
            '<fieldset><legend>2. Project details</legend><div class="frow">%s<div></div></div>'
            '<div class="field" role="group" aria-labelledby="svc-l"><span class="lab" id="svc-l">Required service <span class="req" aria-hidden="true">*</span></span><div class="checks">%s</div><p class="err" id="err-service"></p></div>'
            '%s<div class="field"><label for="f-description">Project description <span class="req" aria-hidden="true">*</span></label><p class="hint" id="f-description-h">What you want to achieve, the current situation and any constraints. 50 to 3,000 characters.</p>'
            '<textarea id="f-description" name="description" maxlength="3000" aria-describedby="f-description-h descCount err-description" data-req="description" data-msg="Describe your project." aria-required="true"></textarea><p class="counter" id="descCount" aria-live="polite">0 / 3,000</p><p class="err" id="err-description"></p></div>'
            '<div class="frow">%s%s</div>%s</fieldset>'
            '<fieldset><legend>3. Confidentiality</legend><div class="field" role="radiogroup" aria-labelledby="nda-l"><span class="lab" id="nda-l">NDA requirement <span class="req" aria-hidden="true">*</span></span>%s<p class="err" id="err-nda"></p></div>'
            '<div class="field"><label class="check"><input type="checkbox" id="f-consent" name="consent" value="Yes" data-req="consent" data-msg="Confirm that we may use these details to respond." aria-describedby="err-consent"> I agree that Sumacom may use these details to respond to my enquiry. <span class="req" aria-hidden="true">*</span></label><p class="err" id="err-consent"></p></div></fieldset>'
            '<p class="note">Submitting opens WhatsApp with your enquiry filled in for our team, with an option to send it by email instead. Nothing is stored on this website. To share files, attach them in WhatsApp or the email.</p>'
            '<div class="btns"><button class="btn btn-primary" type="submit">Send enquiry via WhatsApp</button></div></form>') % (
        ERR_SUM,
        field('name', 'Name', auto='name', msg='Enter your name.'), field('company', 'Company', auto='organization', msg='Enter your company name.'),
        field('designation', 'Designation', auto='organization-title', msg='Enter your designation.'), field('email', 'Business email', 'email', auto='email', msg='Enter your business email address.'),
        field('phone', 'Phone number', 'tel', hint='Include the country code, for example +91.', auto='tel', msg='Enter your phone number.'),
        select('industry', 'Industry', ind_opts, msg='Choose an industry.'), checks,
        field('product', 'Product or molecule', req=False, hint='Name, CAS number or description.'),
        select('existing_scale', 'Existing production scale', [(x, x) for x in ['None', 'Laboratory', 'Pilot', 'Commercial']], req=False),
        select('target_scale', 'Target production scale', [(x, x) for x in ['Laboratory (up to 1 kg)', 'Scale-up (2 to 5 kg)', 'Pilot (up to 1,000 kg)', 'Commercial']], msg='Choose a target production scale.'),
        field('specs', 'Technical specifications', 'textarea', req=False, extra=' maxlength="3000"'), nda)
    steps = ''.join('<li><b>%02d %s</b><span>%s</span><em>%s</em></li>' % (k + 1, E(t), E(p), ('Gate: ' if k < 3 else '') + E(g)) for k, (t, p, g, *_r) in enumerate(METHOD))
    side = ('<aside class="aside sp-side"><h3>What happens next</h3><ol class="next">%s</ol><h3>Confidentiality</h3><p>An NDA is signed before technical disclosure. Choose “Send me your NDA” and we will send ours first.</p>'
            '<h3>Talk to us directly</h3><p>%s<br><a href="%s" target="_blank" rel="noopener">%s Chat on WhatsApp</a></p></aside>') % (
        steps, '<br>'.join(phone_lines(True) + email_lines(True)), WA, ic('wa'))
    body = (hero_page('Start a project', 'Start a Project', SUPPORTING + ' Share your product, process or problem. An NDA is available before technical discussion.', cr)
            + '<section class="section"><div class="wrap two sp"><div class="form-wrap">%s%s</div>%s</div></section>' % (form, success_box('project'), side))
    page('/start-a-project', 'Start a Chemical R&D Project | Sumacom',
         'Share your product, process or problem. NDA available before technical discussion. Receive a feasibility view and quotation.',
         body, cur='/start-a-project', ld=[crumbs_ld(cr)])

def build_contact():
    cr = [('Home', '/'), ('Contact', '/contact')]
    maps = 'https://www.google.com/maps/search/?api=1&query=' + 'IIT+Gandhinagar+Palaj+Gandhinagar+Gujarat+382355'
    cards = ('<div class="contact-cards">'
             '<div class="card">%s<div><h3>Telephone</h3>%s</div></div>'
             '<div class="card">%s<div><h3>Email</h3>%s</div></div>'
             '<div class="card">%s<div><h3>WhatsApp</h3><p><a href="%s" target="_blank" rel="noopener">Chat on WhatsApp</a><br>%s (Rahul Pandey)</p></div></div>'
             '<div class="card">%s<div><h3>Operating address</h3><p>%s<br>%s</p><p><a href="%s" target="_blank" rel="noopener">Get directions</a></p></div></div>'
             '<div class="card">%s<div><h3>Registered office</h3><p>%s</p><p class="note">CIN %s<br>GSTIN %s</p></div></div></div>') % (
        ic('phone', 'ic ib'), ''.join('<p><a href="tel:%s">%s</a><br>%s</p>' % (tel_of(p['phone']), p['phone'], E(p['name'])) for p in TEAM if p.get('phone')),
        ic('mail', 'ic ib'), ''.join('<p>%s<br>%s</p>' % (mail_link(addr=p['email']), E(p['name'])) for p in TEAM if p.get('email')),
        ic('wa', 'ic ib'), WA, PHONE,
        ic('pin', 'ic ib'), LEGAL, '<br>'.join(ADDRESS), maps, ic('doc', 'ic ib'), '<br>'.join(REG_OFFICE), CIN, GSTIN)
    form = ('<form class="form" data-enquiry="general" novalidate>%s<div class="frow">%s%s</div><div class="frow">%s<div></div></div>%s'
            '<div class="field"><label class="check"><input type="checkbox" id="f-consent" name="consent" value="Yes" data-req="consent" data-msg="Confirm that we may use these details to respond." aria-describedby="err-consent"> I agree that Sumacom may use these details to respond to my enquiry. <span class="req" aria-hidden="true">*</span></label><p class="err" id="err-consent"></p></div>'
            '<p class="note">Submitting opens WhatsApp with your message filled in for our team, with an option to send it by email instead. Nothing is stored on this website.</p>'
            '<div class="btns"><button class="btn btn-primary" type="submit">Send via WhatsApp</button></div></form>') % (
        ERR_SUM, field('name', 'Name', auto='name', msg='Enter your name.'), field('email', 'Email', 'email', auto='email', msg='Enter your email address.'),
        field('phone', 'Phone', 'tel', auto='tel', msg='Enter your phone number.', hint='Include the country code, for example +91.'),
        field('message', 'Message', 'textarea', msg='Enter your message.'))
    body = (hero_page('Contact', 'Contact Sumacom', 'Based in Gandhinagar, Gujarat.', cr)
            + ('<section class="section"><div class="wrap two"><div><p class="route"><strong>Have a technical project?</strong> <a href="/start-a-project">Use the project enquiry form.</a></p><h2>General enquiries</h2><div class="form-wrap">%s%s</div></div>%s</div></section>') % (form, success_box('general'), cards))
    page('/contact', 'Contact Sumacom | Chemical R&D Consultancy, Gandhinagar',
         'Contact Sumacom Consultancy in Gandhinagar, Gujarat for chemical R&D, reverse engineering, process development and scale-up projects.',
         body, cur='/contact', ld=[crumbs_ld(cr)])

def build_404():
    body = ('<section class="hero page"><div class="wrap"><p class="eyebrow">Error 404</p><h1>This page could not be found.</h1><p class="lede">The link may be out of date, or the page may have moved.</p>'
            '<div class="btns"><a class="btn btn-primary" href="/">Home</a><a class="btn btn-secondary" href="/services">Services</a><a class="btn btn-secondary" href="/projects">Projects</a><a class="btn btn-secondary" href="/contact">Contact</a></div></div></section>')
    page('/404', 'Page not found | Sumacom', 'The page you were looking for could not be found.', body, noindex=True)

def build_assets():
    mols = rd('mols.json')
    js = rd('molecule.tpl.js').replace('/*MOLS*/[]', mols)
    with open(os.path.join(ROOT, 'assets', 'js', 'molecule.js'), 'w', encoding='utf8', newline='\n') as f:
        f.write(js)
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#0B1F3A"/>'
           '<path d="M16 5l9.5 5.5v11L16 27l-9.5-5.5v-11z" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16" cy="16" r="4.4" fill="none" stroke="#22A7B4" stroke-width="2"/></svg>')
    with open(os.path.join(ROOT, 'assets', 'favicon.svg'), 'w', encoding='utf8') as f:
        f.write(fav)

def build_seo_files():
    robots = 'User-agent: *\nAllow: /\n'
    if SITE_URL:
        robots += 'Sitemap: %s/sitemap.xml\n' % SITE_URL
        urls = ''.join('<url><loc>%s%s</loc></url>' % (SITE_URL, '' if p == '/' else p) for p in PAGES)
        with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf8') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % urls)
    with open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf8') as f:
        f.write(robots)

if __name__ == '__main__':
    build_assets()
    build_home(); build_services()
    for s in SERVICES: build_service(s)
    build_industries()
    for i in INDUSTRIES: build_industry(i)
    build_projects(); build_capabilities(); build_technologies(); build_about(); build_start(); build_contact(); build_404()
    build_seo_files()
    print('Built %d pages' % (len(PAGES) + 1))
