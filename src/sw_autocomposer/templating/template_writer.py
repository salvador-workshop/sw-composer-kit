import argparse, os, random, json, datetime

from ..utils import get_cfg_data
from .template_utils import template_paths, template_strings, transpose_target_list

cfg_data = get_cfg_data()


def write_lilypond_internal_file(filename_stub, content):
    full_filename = f"{filename_stub}.internal.ly"
    full_filepath = os.path.join(cfg_data["lilypond_dir"], full_filename)

    with open(full_filepath, "w") as outfile:
        outfile.write(content)

    return 0


def write_all_schemata():
    return 0


def write_all_schemata_random():
    """Writes all schemata to one random key."""
    random_transpose_target = random.choice(transpose_target_list)
    template_target = template_strings["schema_transpose_keys"]
    random_transpose_expr = template_target.replace(
        "c c", f"c {random_transpose_target}"
    )

    with open(template_paths["all_schemata_random"], "r") as template_file:
        template_content = template_file.read()

    converted_content = template_content.replace(template_target, random_transpose_expr)
    write_lilypond_internal_file("all-schemata-random", converted_content)

    return 0


def write_random_forms():
    random_time_sig = random.choice(cfg_data["time_signatures"])

    random_eight_bar_form_id = f"{random.choice(cfg_data["forms"]["eight_bar"])}.png"
    random_eight_bar_form = f"../data/img/form/{random_eight_bar_form_id}"

    random_small_form_id = f"{random.choice(cfg_data["forms"]["small"])}.png"
    random_small_form = f"../data/img/form/{random_small_form_id}"

    print(random_time_sig, random_eight_bar_form, random_small_form)

    with open(template_paths["random_forms"], "r") as template_file:
        template_content = template_file.read()

    converted_content = template_content.replace(
        template_strings["form_time_signature"], random_time_sig
    )
    converted_content = converted_content.replace(
        template_strings["form_img_path_eight_bar"], random_eight_bar_form
    )
    converted_content = converted_content.replace(
        template_strings["form_img_path_small"], random_small_form
    )

    write_lilypond_internal_file("random-forms", converted_content)
    return 0


def write_random_schemata():
    random_sch_opening = random.choice(cfg_data["schemata"]["opening"])
    random_sch_continuing = random.choice(cfg_data["schemata"]["continuing"])
    random_sch_contrast = random.choice(cfg_data["schemata"]["contrasting"])

    random_transpose_target = random.choice(transpose_target_list)
    template_target = template_strings["schema_transpose_keys"]
    random_transpose_expr = template_target.replace(
        "c c", f"c {random_transpose_target}"
    )

    print(
        random_sch_opening,
        random_sch_continuing,
        random_sch_contrast,
    )

    sch_id_var_opening = random_sch_opening["var"]
    sch_id_var_continuing = random_sch_continuing["var"]
    sch_id_var_contrast = random_sch_contrast["var"]
    gen_datetime = datetime.datetime.now()
    gen_datetime_val = gen_datetime.strftime("%b %d, %Y (%H:%M:%S)")

    sch_label_opening = random_sch_opening["name"]
    sch_label_continuing = random_sch_continuing["name"]
    sch_label_contrast = random_sch_contrast["name"]

    sch_path_opening = f"../data/schemata/opening/{random_sch_opening["id"]}.ly"
    sch_path_continuing = (
        f"../data/schemata/continuing/{random_sch_continuing["id"]}.ly"
    )
    sch_path_contrast = f"../data/schemata/contrasting/{random_sch_contrast["id"]}.ly"

    # ------------------------------------------------------------

    with open(template_paths["random_schemata_vars"], "r") as template_file:
        og_content_vars = template_file.read()

    out_content_vars = og_content_vars.replace(
        template_strings["schema_path_opening"], sch_path_opening
    )
    out_content_vars = out_content_vars.replace(
        template_strings["schema_path_continuing"], sch_path_continuing
    )
    out_content_vars = out_content_vars.replace(
        template_strings["schema_path_contrast"], sch_path_contrast
    )
    out_content_vars = out_content_vars.replace(
        template_strings["generation_datetime"], gen_datetime_val
    )

    write_lilypond_internal_file("random-schemata-vars", out_content_vars)

    # ------------------------------------------------------------

    with open(template_paths["random_schemata"], "r") as template_file:
        og_content_main = template_file.read()

    out_content = og_content_main.replace(
        template_strings["schema_id_var_opening"], sch_id_var_opening
    )
    out_content = out_content.replace(
        template_strings["schema_id_var_continuing"], sch_id_var_continuing
    )
    out_content = out_content.replace(
        template_strings["schema_id_var_contrast"], sch_id_var_contrast
    )

    out_content = out_content.replace(
        template_strings["schema_label_opening"], sch_label_opening
    )
    out_content = out_content.replace(
        template_strings["schema_label_continuing"], sch_label_continuing
    )
    out_content = out_content.replace(
        template_strings["schema_label_contrast"], sch_label_contrast
    )

    out_content = out_content.replace(template_target, random_transpose_expr)

    write_lilypond_internal_file("random-schemata", out_content)
    return 0
