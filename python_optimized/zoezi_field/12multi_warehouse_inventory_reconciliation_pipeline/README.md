# MULTI WAREHOUSE INVENTORY RECONCILIATION PIPELINE

The company
You are working as a junior Data Engineer for Zoezi Logistics, a Canadian supply chain company operating distribution centres across Alberta.

The company manages warehouses in:

- Edmonton
- Calgary
- Red Deer
- Lethbridge
- Fort McMurray
  Every warehouse periodically submits inventory reconciliation reports.

These reports compare the quantity of inventory physically counted in a warehouse against the quantity recorded in the company's inventory management system.
The business problem
Management has discovered several operational issues.

Some warehouses submit incorrect inventory quantities. Others submit duplicate inventory records.

Occasionally, files contain missing warehouse identifiers, invalid dates, incorrect product information, and inconsistent numerical formats.

Worse, a corrupted file from one warehouse sometimes interrupts processing for all warehouses.

Management wants an automated system that can:

1. Discover incoming inventory reconciliation files.
2. Read CSV and JSON files.
3. Validate their structure.
4. Convert incoming values into appropriate Python data types.
5. Identify invalid and duplicate records.
6. Calculate inventory discrepancies.
7. Classify inventory reconciliation outcomes.
8. Produce warehouse-level reconciliation summaries.
9. Record processing activities using Python logging.
10. Continue processing other files when one fails.
11. Generate batch-level execution metrics.
12. Allow operators to control execution through command-line arguments.

## Pipeline visual data flow

INPUT_DIR + FILE_PATTERN(CLI argument)

│

▼

process_all_files()

│

scan_folder()

│	returns list(Path)

▼

├	─	─ 	─	process_one_file()	─	─	─	┐

│						▼

│		┌	─	─	file_path1	─	─	┐

│						▼

│					extract_tbl()

│						│	read and extract table

│						▼

│					convert_data()

│						│	convert table

│						▼

│					validity_tbl_split()

│					│				│

│					▼				▼

│				invalid				valid

│									    │

│									   ▼

│								transform_tbl()

│										│

│										▼

│								warehouse_synopsis()

│										│

│										▼

│								product_synopsis()

│										│

│										▼

│								write_output()

│										│

│										▼

│				┌		─		─		┴		─		─		┐

│				▼												▼

│	build_success_file_metrics()					build_failed_file_metrics()

│				└	     ─		─		┬		─		─		┘

│										▼

│										▼

│								{returns one file result}

│										│

├			┌	─	─	file_path2	─	─	┐

├			┌	─	─	file_path3	─	─	┐

│										│

▼										▼

└		─		─		─		─		─		┐

										▼

									execute	()

										│

										▼

								pipeline_digest()

										│	summarizes pipeline metrics

								execute_multi_warehouse_inventory_pipeline()

										│	runs the main (execute) function

									print & write final report

## Orchestration levels

The pipeline has three levels of control:

### Level one: `execute.py`

This is the pipleine entry point. It's responsibility is to:

* start the pipeline
* call `process_all_files()`
* receive the final run results
* Activates logging module (logging configuration)
* print the overall execution report

### Level 2:  `process_all_files()`

This controls the entire batch. Its's responsibility is to:

* scan the input folder
* receive the discovered file_paths
* process each file
* collect each file result
* create run levels totals
* handle folder level failures

This function orchestrates the batch

the expectes output of `process_all_files` is **file_results**

### Level 3:  `process_one_file()`

This controls one file. Its's responsibility is to:

* read one file
* convert values
* validate rows
* create function that is used to get invalid & valid rows
* transform valid rows
* summarize transformed rows
* write file level outputs

## Configuration modules

``configure.py``

holds the variables used in the pipeline

``log_config.py``

Orchestrates the pipeline logs

### CLI modules

``cmd_argument.py``

Designs the use of commandline in the pipeline for aquiring the ``file_pattern`` to

be used in the pipeline when calling the main execute module.
