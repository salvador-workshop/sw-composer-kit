import argparse, os, random, json, subprocess, sys

from .templating.template_writer import write_random_forms, write_random_schemata
from .utils import get_cfg_data

cfg_data = get_cfg_data()


def generate_prompts():
    write_random_forms()
    write_random_schemata()

    cmd_backend_opt = "ps"  # 'ps', 'cairo', or 'svg'
    cmd_infile_path = cfg_data["prompts_filepath"]
    cmd_outfile_path = os.path.join(cfg_data["output_dir_pdf"], 'composition-prompts')
    cmd_log_path = cfg_data["lilypond_log_filepath"]

    cmd_string = f"lilypond -dbackend={cmd_backend_opt} -l DEBUG -o {cmd_outfile_path} {cmd_infile_path} &> {cmd_log_path}"

    print(cmd_backend_opt)
    print(cmd_infile_path)
    print(cmd_outfile_path)
    print(cmd_log_path)
    print(cmd_string)

    try:
        retcode = subprocess.call(cmd_string, shell=True)
        if retcode < 0:
            print("> Lilypond process terminated by signal", -retcode, file=sys.stderr)
        else:
            print("> Lilypond process returned", retcode, file=sys.stderr)
    except OSError as e:
        print("> Execution failed:", e, file=sys.stderr)
