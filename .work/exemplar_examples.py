
# Pathogen Exemplar example sentences for the advISO glossary.
# Each term maps to (wet lab example, bioinformatics example). None = leave the bioinformatics example empty.
EX = {
"Acceptability criteria": (
 "Acceptability criteria for Exemplar sequencing library preparation required the no-template control to produce no library and the positive control to pass before the run could be sequenced.",
 "Acceptability criteria in the Exemplar sequencing pipeline required at least 95% of the genome to be covered at 100× or more, with a mean depth of at least 1,000×, before a sample's results could be released."),
"Accreditation": (
 "The laboratory extended its ISO 15189 accreditation to include Exemplar sequencing, after an assessment of every step from sample receipt to report authorisation.",
 None),
"Adequacy": (
 "Before Exemplar sequencing went live, the adequacy of the laboratory's refrigerator space and thermocycler capacity was reviewed against the expected number of samples each week.",
 "The adequacy of the compute cluster and storage was reviewed before Exemplar sequencing went live, to confirm they could analyse the expected number of runs within the turnaround time and keep the data for the retention period."),
"Authorisation": (
 "Each Exemplar sequencing report was authorised by an Authorised Signatory, a second clinical scientist named on the signatory list, before it could be released to the requesting clinician.",
 None),
"Calibration": (
 "The pipettes used for Exemplar sequencing library preparation were calibrated every six months under LAB-SOP-008, and any pipette outside tolerance was taken out of use.",
 "The Exemplar sequencing pipeline was run on samples of known lineage and resistance profile to confirm that the 5% variant frequency threshold gave reliable calls, and its parameters were then fixed in the production release."),
"Change control": (
 "A change of library preparation kit for Exemplar sequencing was managed through change control, with verification of the new kit and retraining of staff completed before it was used for patient samples.",
 "Change control was used when a new version of the resistance mutation catalogue was released: the update was verified under BIO-SOP-006, the production release was updated, and EX-BIO-SOP-002 was revised from version 4.0 to 4.1."),
"Change request": (
 "A change request was raised against EX-PRE-SOP-001 after sample reception staff found that the stability limit in the SOP no longer matched the Exemplar sequencing user guide.",
 "A bioinformatician raised a change request against EX-BIO-SOP-002 because the new resistance mutation catalogue changed the catalogue version listed in its Resources & Tools section."),
"Checklists": (
 "During the internal audit of Exemplar sequencing sample reception, a checklist was used to confirm that request forms were scanned, samples were registered in LIMS and rejections were recorded with a rejection code.",
 "A checklist was used during the audit of the Exemplar sequencing pipeline to confirm that each production release had an approved merge request, a passing test run and a verification record."),
"Clinical accuracy": (
 "The clinical accuracy of Exemplar sequencing was assessed by comparing its resistance predictions with the treatment outcomes of the patients tested during validation.",
 "The clinical accuracy of the Exemplar sequencing pipeline was confirmed by comparing its predicted resistance to Drug A with phenotypic susceptibility results for the same validation samples."),
"Clinical decision limits": (
 "The Exemplar sequencing reporting guidance defined resistance to a first-line treatment as a clinical decision point, so such results were telephoned to the requester as urgent.",
 "Exemplar sequencing reports resistance variants present in at least 5% of reads and supported by at least 50 reads; variants below this limit are not reported, as they cannot be reliably told apart from sequencing errors."),
"Commutability": (
 "The commercial Pathogen Exemplar reference material was checked for commutability by confirming that it behaved like patient samples through extraction and library preparation.",
 "Simulated Exemplar sequencing reads were found to lack commutability, as they did not reproduce the uneven coverage seen in patient samples, so real control samples were added to the validation set."),
"Comparability": (
 "The comparability of Exemplar sequencing results was confirmed when the laboratory and a partner laboratory sequenced the same ten samples and reported the same lineages and resistance markers.",
 "Comparability between pipeline releases was checked by re-analysing earlier Exemplar sequencing runs with the new release and confirming that lineage assignments and resistance calls were unchanged."),
"Competence": (
 "A biomedical scientist demonstrated competence in Exemplar sequencing library preparation by completing supervised runs and a library preparation competency assessment before working independently.",
 "A bioinformatician demonstrated competence by running the Exemplar sequencing pipeline, reviewing results QC in the QC release database and recording clear reasons for every failed sample."),
"Competence record": (
 "Each biomedical scientist's competence record for Exemplar sequencing held their completed library preparation competency assessments, training records and authorisation to work independently.",
 "Each bioinformatician's competence record was held in the competency database, showing their signed-off level in each framework sub-area, its expiry date, and the SOPs they were authorised to perform under BIO-SOP-009."),
"Consensus data": (
 "Consensus results from three laboratories that sequenced the same Pathogen Exemplar reference strains were used to set the expected lineage and resistance profile of the positive control.",
 "The Exemplar sequencing pipeline was validated against consensus variant calls agreed by three independent pipelines, so that each expected resistance marker was supported by more than one method."),
"Contamination": (
 "Contamination was suspected when the no-template control in an Exemplar sequencing library preparation run produced a library, so the run was not sequenced and was repeated.",
 "Contamination was suspected when an Exemplar sequencing sample had a high proportion of human reads and only 41% of reads assigned to the pathogen, below the 80% threshold, so the sample was failed and returned to the wet laboratory."),
"Controls (positive/negative)": (
 "Every Exemplar sequencing library preparation run included a positive control of known sequence and a no-template control, and a run whose controls failed was not sequenced.",
 "In the Exemplar sequencing pipeline, the positive control had to give lineage EX.2.1 and resistance marker R1, and the no-template control had to fail on depth; if either control failed, no sample on the run was released."),
"Correction factors": (
 "When quantifying Exemplar sequencing libraries, a dilution factor was applied to convert the measured concentration of the diluted library back to that of the original library.",
 "Exemplar sequencing reports variant frequencies as raw read percentages without correction factors, because validation showed no systematic bias that needed correcting."),
"Corrective action": (
 "After two Exemplar sequencing no-template controls produced libraries in the same month, the corrective action was to move library set-up into a separate pre-PCR room and retrain staff.",
 "After an Exemplar sequencing run was analysed with an out-of-date lineage scheme, the corrective action was to add an automated check that compares every resource version with the resource version log before the pipeline starts."),
"Cross audit": (
 "In a cross audit, staff from the partner laboratory audited Exemplar sequencing sample reception against EX-PRE-SOP-001, and the laboratory audited theirs in return.",
 "In a cross audit, a bioinformatician from the partner laboratory reviewed how Exemplar sequencing pipeline changes were code reviewed and verified under BIO-SOP-004 and BIO-SOP-006."),
"Development": (
 "Development of the Exemplar sequencing wet laboratory workflow included trialling two library preparation kits on reference strains before Illumina DNA Prep was chosen and validated.",
 "Development of the Exemplar sequencing pipeline followed a defined plan: each component was written as a Nextflow module, tested on synthetic datasets, code reviewed, and then validated as a whole in EX-BIO-VAL-001."),
"Deviations": (
 "A deviation was recorded when an Exemplar sequencing sample was accepted 80 hours after collection, outside the 72-hour stability period, on the agreement of the laboratory section lead.",
 "A deviation was recorded when an Exemplar sequencing run was relaunched with a non-default setting to work around a cluster failure, and the analysis was checked by the Lead Bioinformatician before release."),
"Discrepancy": (
 "A discrepancy was found when the date of birth on an Exemplar sequencing request form did not match the sample label, so the sample was put on hold in LIMS.",
 "A discrepancy was found when the laboratory number in an Exemplar sequencing analytical report did not match the entry in the QC release database, so the sample was failed and the cause investigated."),
"Document control": (
 "Document control ensured that only the current version of EX-LAB-SOP-003 and the Illumina DNA Prep worksheet were available in the laboratory, and that superseded versions were withdrawn and archived.",
 "Document control ensured that EX-BIO-SOP-002 was updated, reviewed and authorised at the same time as the pipeline release it describes was deployed."),
"Equipment": (
 "The sequencer, thermocyclers and pipettes used for Exemplar sequencing were listed on the equipment register, each with a maintenance and calibration schedule.",
 "The compute cluster used to run the Exemplar sequencing pipeline was recorded on the equipment register, with planned maintenance windows agreed with the IT team."),
"Expiry date": (
 "Illumina DNA Prep reagents past their expiry date were removed from the Exemplar sequencing reagent store and discarded.",
 "When the Python runtime used by the Exemplar sequencing pipeline reached end of support, an upgrade was planned and verified under change control."),
"External audit": (
 "During the UKAS assessment, the assessors observed Exemplar sequencing samples being received, registered and placed on the extraction worklist.",
 "During the UKAS assessment, the assessors traced an Exemplar sequencing result back through the QC release database to the pipeline release and reference resource versions used."),
"External Quality Assessment (EQA)": (
 "The laboratory took part in an EQA scheme for Pathogen Exemplar sequencing, processing the scheme's samples alongside routine Exemplar sequencing samples.",
 "For each EQA round, the bioinformatics team compared the Exemplar sequencing pipeline's lineage and resistance calls for the scheme samples with the expected results, and the Lead Clinical Scientist reviewed performance."),
"Finding": (
 "An audit finding noted that Exemplar sequencing refrigerator temperatures had not been recorded on two weekends.",
 "An audit finding noted that two failed Exemplar sequencing samples had no reason recorded in the QC release database."),
"Functional specification": (
 "The functional specification for Exemplar sequencing sample reception required every accepted sample to receive a unique laboratory number and be traceable to its request form.",
 "The functional specification for the Exemplar sequencing pipeline required it to take paired-end FASTQ files and produce a consensus sequence, a lineage, a resistance profile and a results QC summary for each sample."),
"Improved performance": (
 "Improved performance was shown when moving Exemplar sequencing library preparation to a 96-well plate format cut hands-on time per run by a third.",
 "Improved performance was shown when a new pipeline release cut Exemplar sequencing analysis time from 9 hours to 5 hours per run, with lineage and resistance calls unchanged on the verification dataset."),
"Incident": (
 "An incident was raised under QMS-POL-005 when an Exemplar sequencing report that had already been issued was found to give the wrong resistance result.",
 "An incident was raised when an Exemplar sequencing run was analysed with a superseded resistance mutation catalogue and the error was found after the reports had been released."),
"Inconsistencies": (
 "Inconsistencies were found between the Run ID on the Illumina DNA Prep worksheet and the UDI indexing log, prompting a check of the plate map before sequencing.",
 "Inconsistencies were found between the catalogue version listed in EX-BIO-SOP-002 and the version recorded in the pipeline's run records."),
"Installation Qualification (IQ)": (
 "Installation qualification confirmed that the new Illumina MiSeq i100 used for Exemplar sequencing was installed and connected to the network as the manufacturer specified.",
 "Installation qualification confirmed that the Exemplar sequencing pipeline, its containers and reference resources were installed correctly on the compute cluster before verification began."),
"Interferences": (
 "Human DNA in Exemplar sequencing samples interferes with sequencing, because human reads take up sequencing capacity and reduce the depth achieved on the pathogen genome.",
 "Index misassignment between Exemplar sequencing samples on the same run can produce low-level reads from another sample, which is one reason variants below 5% are not reported."),
"Internal audit": (
 "An internal audit of Exemplar sequencing library preparation checked that each run's worksheet, plate map and index log entry were complete and linked to the reagent lots used.",
 "An internal audit of Exemplar sequencing bioinformatics checked that every authorised run had its controls reviewed and a reason recorded for each failed sample in the QC release database."),
"Internal Quality Control (IQC)": (
 "Each Exemplar sequencing library preparation run included a positive control and a no-template control as internal quality control.",
 "The positive control and no-template control on every Exemplar sequencing run were checked in the QC release database before any sample results were reviewed."),
"Language": (
 "The Exemplar sequencing SOPs used \"no-template control\" consistently across library preparation, sequencing and analysis, so every team meant the same thing by it.",
 None),
"Management system": (
 "Exemplar sequencing was brought into the laboratory's management system, with its SOPs, forms and records controlled in the same way as every other examination.",
 "The bioinformatics procedures for Exemplar sequencing, such as pipeline code review and change control, were brought into the laboratory's management system alongside the wet laboratory procedures."),
"Measurement uncertainty": (
 "The uncertainty in Exemplar sequencing library concentrations was estimated from repeat measurements of the positive control, and considered when pooling libraries.",
 "Validation of the Exemplar sequencing pipeline showed that variant frequencies varied between repeat runs, so resistance variants close to the 5% reporting threshold are flagged for review."),
"Method": (
 "Exemplar sequencing libraries are prepared using bead-linked transposome chemistry, the method of the Illumina DNA Prep kit.",
 "The Exemplar sequencing pipeline uses reference-based assembly against the EXREF-2 reference genome to build each sample's consensus sequence."),
"Metrological traceability": (
 "The pipettes used for Exemplar sequencing library preparation were calibrated with balances traceable to national mass standards.",
 "The resistance calls of the Exemplar sequencing pipeline were made traceable by recording the version of the resistance mutation catalogue and reference genome used for every result."),
"Near-miss": (
 "A near-miss occurred when an Exemplar sequencing sample was nearly placed on the main rack instead of the quarantine rack, but the Hold flag in LIMS was noticed in time.",
 "A near-miss occurred when an Exemplar sequencing run was about to be authorised with its no-template control above the depth limit, but the QC release database blocked the authorisation."),
"Noise": (
 "Low-level background signal in the Exemplar sequencing no-template control was treated as noise, provided its mean depth stayed below 10×.",
 "Sequencing errors create low-level noise at every position, so the Exemplar sequencing pipeline only reports resistance variants present in at least 5% of reads."),
"Non-conformance": (
 "A non-conformance was recorded under QMS-SOP-004 when an Exemplar sequencing sample was delayed in sample reception and arrived at the laboratory outside its stability period.",
 "A non-conformance was recorded under QMS-SOP-004 when an Exemplar sequencing run was analysed with a pipeline release that had not been verified for clinical use."),
"Patient safety": (
 "To protect patient safety, Exemplar sequencing samples with fewer than two matching patient identifiers were rejected, and the requester was asked for a repeat sample.",
 "To protect patient safety, the Exemplar sequencing pipeline reports a drug as \"unable to determine\" when depth at its resistance positions is below 1,000×, rather than reporting no resistance."),
"Performance Qualification (PQ)": (
 "Performance qualification of the new sequencer showed that it ran the expected number of Exemplar sequencing runs each week for a month with all controls passing.",
 "Performance qualification showed that the Exemplar sequencing pipeline completed every run within six hours on the compute cluster during the first month of routine use."),
"Performance reporting": (
 "Each quarter, Exemplar sequencing performance was reported against targets for sample rejection rates, library preparation failures and turnaround time.",
 None),
"Performance review": (
 "The annual performance review of Exemplar sequencing looked at turnaround times, EQA results and the number of repeat samples requested.",
 "The performance review of the Exemplar sequencing pipeline looked at failed runs, relaunches and the proportion of samples failing results QC over the year."),
"Performance verification": (
 "Performance verification confirmed that a new lot of Illumina DNA Prep reagents gave the expected results for the Exemplar sequencing positive control before it was used for patient samples.",
 "Performance verification confirmed that a new Exemplar sequencing pipeline release gave the expected lineage and resistance results on the verification dataset before it was released for clinical use."),
"Preparation": (
 "Preparation for an Exemplar sequencing library run included bringing the Illumina DNA Prep reagents to room temperature and completing the plate map.",
 "Preparation of an Exemplar sequencing run for analysis included transferring its FASTQ files to the production server and checking that they were complete."),
"Preventive actions": (
 "As a preventive action, the laboratory introduced a second-person check of the Exemplar sequencing plate map before library preparation, to avoid sample mix-ups.",
 "As a preventive action, automated tests were added to the Exemplar sequencing pipeline repository, so that every merge request is tested before it is reviewed."),
"Preventive maintenance": (
 "Preventive maintenance of the Exemplar sequencing thermocyclers was carried out under LAB-SOP-007 and recorded in the equipment log.",
 "After monthly security patching of the compute cluster, the Exemplar sequencing positive control was rerun to confirm that results were unchanged."),
"Procedure": (
 "EX-LAB-SOP-003 sets out the procedure for preparing Exemplar sequencing libraries with the Illumina DNA Prep kit.",
 "EX-BIO-SOP-002 sets out the procedure for running the Exemplar sequencing pipeline, reviewing results QC and authorising runs for the clinical scientists."),
"Process": (
 "The Exemplar sequencing process turns a clinical sample into a clinical report in ten steps, from request and sample receipt to storage and archival.",
 "The Exemplar sequencing analysis process turns FASTQ files into an analytical report through read QC, assembly, variant calling, annotation, lineage assignment and results QC."),
"Quality": (
 "The quality of Exemplar sequencing libraries was judged against the expected yield and fragment size before they were pooled for sequencing.",
 "The quality of each Exemplar sequencing sample's results was judged against the results QC thresholds for coverage, depth and reads assigned to the pathogen."),
"Quality control": (
 "Quality control in Exemplar sequencing library preparation included a positive control, a no-template control and a check of each library's concentration.",
 "Results QC in the Exemplar sequencing pipeline checks each sample's genome coverage, mean depth, depth at resistance positions and the proportion of reads assigned to the pathogen."),
"Quality indicators": (
 "Quality indicators for Exemplar sequencing included the proportion of samples rejected at receipt and the turnaround time from receipt to authorisation.",
 "Quality indicators for Exemplar sequencing bioinformatics included the proportion of runs needing relaunch and the proportion of samples failing results QC."),
"Quality Management System (QMS)": (
 "The laboratory's QMS covered every Exemplar sequencing procedure, from sample receipt (EX-PRE-SOP-001) to the management of nonconforming work (QMS-SOP-004).",
 None),
"Reagent lot": (
 "Each Illumina DNA Prep reagent lot was recorded on the Exemplar sequencing worksheet and linked to the Run ID, so any run could be traced to the reagents used.",
 "Each Exemplar sequencing run record captured the pipeline release, container versions and reference resource versions, so every result could be traced to the environment that produced it."),
"Reference": (
 "The Illumina DNA Prep Reference Guide is listed as an external reference in EX-LAB-SOP-003.",
 "Exemplar sequencing reads are assembled against the EXREF-2 reference genome, whose version is recorded in the resource version log."),
"Reference material": (
 "A characterised Pathogen Exemplar reference strain was used as the positive control in every Exemplar sequencing library preparation run.",
 "The Exemplar sequencing pipeline was verified using sequence data from characterised reference strains with known lineages and resistance markers."),
"Reporting": (
 "Authorised Exemplar sequencing reports were released electronically from LIMS to the requesting clinician.",
 "The Exemplar sequencing pipeline produces an analytical report for the clinical scientists, which is released only when the duty bioinformatician authorises the run in the QC release database."),
"Requirement for reports": (
 "Every Exemplar sequencing report had to include the patient identifiers, laboratory number, sample type, date of collection, results and the name of the Authorised Signatory.",
 "Each Exemplar sequencing analytical report had to state the pipeline release, resistance mutation catalogue version and lineage scheme version used."),
"Result validity": (
 "The validity of results on an Exemplar sequencing run depended on its positive control giving the expected result and its no-template control giving none.",
 "An Exemplar sequencing result was valid for release only if the sample passed results QC, both run controls passed, and the analysis used the current production release and reference resources."),
"Review": (
 "Each Exemplar sequencing report was reviewed by an Authorised Signatory, who checked the patient identity, analytical basis and interpretation before authorising it.",
 "Every change to the Exemplar sequencing pipeline was reviewed by a second bioinformatician through a merge request under BIO-SOP-004 before it was merged."),
"Risk analysis": (
 "A risk analysis of Exemplar sequencing sample reception identified sample mislabelling and delays in transport as the highest risks.",
 "A risk analysis of the Exemplar sequencing pipeline identified using an out-of-date resistance mutation catalogue as a high risk, leading to an automated check of resource versions."),
"Risk management": (
 "Risk management for Exemplar sequencing included a second-person check of the plate map to reduce the risk of samples being swapped during library preparation.",
 "Risk management for the Exemplar sequencing pipeline included code review, automated tests on every merge request and verification of every MAJOR or MINOR release before clinical use."),
"Sample/specimen": (
 "Each Exemplar sequencing sample was given a unique laboratory number in LIMS when it was registered at sample reception.",
 "In the Exemplar sequencing pipeline, each sample's FASTQ files, consensus sequence and results are identified by its laboratory number and the Run ID."),
"Sample quality": (
 "Exemplar sequencing samples received more than 72 hours after collection were rejected with code R04, as their quality could no longer be relied on.",
 "Sample quality in Exemplar sequencing is judged from the sequence data, for example a sample with a high proportion of human reads fails results QC and is returned to the wet laboratory."),
"Scope": (
 "The scope of EX-LAB-SOP-003 covers Exemplar sequencing library preparation with the Illumina DNA Prep kit only, and excludes nucleic acid extraction.",
 "The scope of EX-BIO-SOP-002 covers analysis of Exemplar sequencing runs with the production release of the pipeline, and excludes interpretation and changes to the pipeline."),
"Selection": (
 "Illumina DNA Prep was selected for Exemplar sequencing because it gave even coverage of the pathogen genome from low-input extracts.",
 "The EXREF-2 reference genome was selected for the Exemplar sequencing pipeline because it was closely related to the circulating lineages, and the rationale was recorded in the validation report."),
"Selectivity": (
 "Exemplar sequencing extraction was shown to be selective by recovering pathogen nucleic acid from samples with a high background of human cells.",
 "The Exemplar sequencing pipeline showed high selectivity by assigning pathogen reads correctly while excluding human reads before assembly."),
"Sensitivity": (
 "During validation, Exemplar sequencing detected all samples containing the pathogen above the stated limit of detection.",
 "During validation, the Exemplar sequencing pipeline detected 98% of known resistance variants present in at least 5% of reads."),
"SI units": (
 "Exemplar sequencing library concentrations were recorded in ng/µL and library fragment sizes in base pairs.",
 "Depth in the Exemplar sequencing pipeline is reported as the number of reads covering each base of the genome, written for example as 1,000×."),
"Specificity": (
 "During validation, Exemplar sequencing gave no false positives in samples that did not contain the pathogen.",
 "During validation, the Exemplar sequencing pipeline called no resistance variants in samples known to be fully susceptible, showing high specificity."),
"Standard Operating Procedure (SOP)": (
 "EX-PRE-SOP-001 is the SOP for receiving Exemplar sequencing requests and samples, checking them against the acceptance criteria and registering them in LIMS.",
 "EX-BIO-SOP-002 is the SOP for Exemplar sequencing bioinformatics analysis, results QC and release, and is reviewed and authorised under document control like any other SOP."),
"Storage space": (
 "Refrigerator space for Exemplar sequencing samples was monitored so that samples could be kept for the stored sample retention period before discard.",
 "Storage space for Exemplar sequencing data was planned so that raw reads and reports could be kept in hot storage for 3 months, medium storage for up to 1 year and then the long-term archive."),
"Suitability": (
 "The suitability of each Exemplar sequencing sample was checked at receipt against the acceptance criteria in EX-PRE-SOP-001.",
 "The suitability of the resistance mutation catalogue was reviewed whenever a new version was released, before it was used in the Exemplar sequencing pipeline."),
"Technical knowledge": (
 "Staff preparing Exemplar sequencing libraries needed technical knowledge of tagmentation and limited-cycle PCR to recognise when a run had failed.",
 "Bioinformaticians maintaining the Exemplar sequencing pipeline needed technical knowledge of Nextflow, containers and variant calling to make and review changes safely."),
"Traceability": (
 "Each Exemplar sequencing library could be traced to the sample, operator, reagent lots and index set used, through the worksheet and UDI indexing log.",
 "Each Exemplar sequencing result could be traced back through the QC release database to the run's FASTQ files, the pipeline release and the reference resource versions used."),
"Training / re-training": (
 "Staff were retrained on EX-LAB-SOP-003 when the UDI indexing log was introduced, and the training was recorded before they prepared libraries again.",
 "Bioinformaticians were retrained when a new version of the QC release database changed how failed samples were recorded."),
"Test": (
 "Exemplar sequencing is the test requested by clinicians to predict resistance and assign a lineage for Pathogen Exemplar.",
 "Within Exemplar sequencing, the bioinformatics analysis is the part of the test that turns sequence data into a consensus sequence, a lineage and a resistance profile."),
"Tolerance": (
 "The thermocycler block temperature for Exemplar sequencing library preparation was allowed a tolerance of ±0.5 °C at maintenance checks.",
 "When a new pipeline release was verified, variant frequencies for the positive control were allowed a tolerance of ±1 percentage point compared with the previous release."),
"Trueness": (
 "The trueness of Exemplar sequencing library quantification was checked by measuring a standard of known concentration with each batch.",
 "The trueness of the Exemplar sequencing pipeline's variant frequencies was checked against reference strains mixed in known proportions, which showed no systematic bias."),
"User": (
 "The users of Exemplar sequencing are the clinicians who request it and receive its reports.",
 "The users of the Exemplar sequencing pipeline's analytical report are the clinical scientists who interpret the results and draft the clinical report."),
"User requirement specification": (
 "The user requirement specification for Exemplar sequencing stated that clinicians needed a resistance prediction within five working days of sample receipt.",
 "The user requirement specification for the Exemplar sequencing pipeline stated that it must report each sample's lineage and its resistance to every drug in the resistance mutation catalogue."),
"Validation": (
 "Validation of Illumina DNA Prep for Exemplar sequencing (EX-LAB-VAL-003) showed that the kit gave suitable libraries from all accepted sample types.",
 "Validation of the Exemplar sequencing pipeline (EX-BIO-VAL-001) set the results QC thresholds and showed that resistance variants at 5% or more were detected reliably."),
"Verification": (
 "A new lot of Illumina DNA Prep reagents was verified by preparing the Exemplar sequencing positive control and confirming the expected result before patient samples were processed.",
 "Each MAJOR or MINOR release of the Exemplar sequencing pipeline was verified under BIO-SOP-006 by confirming that it gave the expected results on the verification dataset."),
"Workbench": (
 "Exemplar sequencing library set-up was carried out on a dedicated pre-PCR workbench, separate from the bench used for amplified libraries.",
 "The Exemplar sequencing pipeline runs only in the production environment on the compute cluster, never on personal workstations, so every run uses the same controlled set-up."),
}
