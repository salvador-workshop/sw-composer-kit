import argparse, os, random, json, subprocess, sys

from .templating.template_writer import write_random_forms, write_random_schemata
from .utils import get_cfg_data

cfg_data = get_cfg_data()


def generate_all_schemata():
    cmd_backend_opt = "ps"  # 'ps', 'cairo', or 'svg'
    cmd_infile_path = os.path.join(cfg_data["lilypond_dir"], 'all-schemata.ly')
    cmd_outfile_path = os.path.join(cfg_data["output_dir_pdf"], "all-schemata")
    cmd_log_path = cfg_data["lilypond_log_filepath"]

    cmd_string = f"lilypond -dbackend={cmd_backend_opt} -l DEBUG --png --pdf -o {cmd_outfile_path} {cmd_infile_path} &> {cmd_log_path}"

    try:
        retcode = subprocess.call(cmd_string, shell=True)
        if retcode < 0:
            print("> Lilypond process terminated by signal", -retcode, file=sys.stderr)
        else:
            print("> Lilypond process returned", retcode, file=sys.stderr)
    except OSError as e:
        print("> Execution failed:", e, file=sys.stderr)

    return 0


def generate_all_forms():
    cmd_backend_opt = "ps"  # 'ps', 'cairo', or 'svg'
    cmd_infile_path = os.path.join(cfg_data["lilypond_dir"], 'all-forms.ly')
    cmd_outfile_path = os.path.join(cfg_data["output_dir_pdf"], "all-forms")
    cmd_log_path = cfg_data["lilypond_log_filepath"]

    cmd_string = f"lilypond -dbackend={cmd_backend_opt} -l DEBUG --png -dresolution=144 --pdf -o {cmd_outfile_path} {cmd_infile_path} &> {cmd_log_path}"

    try:
        retcode = subprocess.call(cmd_string, shell=True)
        if retcode < 0:
            print("> Lilypond process terminated by signal", -retcode, file=sys.stderr)
        else:
            print("> Lilypond process returned", retcode, file=sys.stderr)
    except OSError as e:
        print("> Execution failed:", e, file=sys.stderr)

    return 0


def generate_prompt_inventory():
    generate_all_forms()
    generate_all_schemata()
