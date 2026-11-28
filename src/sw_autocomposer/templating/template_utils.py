import argparse, os, random, json
from ..utils import get_cfg_data

cfg_data = get_cfg_data()

template_paths = {
    "all_schemata": os.path.join(
        cfg_data["lilypond_templates_dir"], "all-schemata-template.ly"
    ),
    "all_schemata_random": os.path.join(
        cfg_data["lilypond_templates_dir"], "all-schemata-template.ly"
    ),
    "random_schemata": os.path.join(
        cfg_data["lilypond_templates_dir"], "all-schemata-template.ly"
    ),
    "random_schemata": os.path.join(cfg_data["lilypond_templates_dir"], "random-schemata.ly"),
    "random_schemata_vars": os.path.join(cfg_data["lilypond_templates_dir"], "random-schemata-vars.ly"),
    "random_forms": os.path.join(cfg_data["lilypond_templates_dir"], "random-forms.ly"),
}

template_strings = {
    "schema_transpose_keys": "\\transpose c c",
    "generation_datetime": "GenerationDateTime",
    "schema_id_var_opening": "SchemaIdVarOpening",
    "schema_id_var_continuing": "SchemaIdVarContinuing",
    "schema_id_var_contrast": "SchemaIdVarContrast",
    "schema_label_opening": "SchemaLabelOpening",
    "schema_label_continuing": "SchemaLabelContinuing",
    "schema_label_contrast": "SchemaLabelContrast",
    "schema_path_opening": "SchemaPathOpening",
    "schema_path_continuing": "SchemaPathContinuing",
    "schema_path_contrast": "SchemaPathContrast",
    "form_time_signature": "FormTimeSignature",
    "form_img_path_eight_bar": "FormImgPathEightBar",
    "form_img_path_small": "FormImgPathSmall",
}

transpose_target_list = [
    "c",
    "g,",
    "d",
    "a,",
    "e",
    "b,",
    "fs,",
    "gf,",
    "df",
    "af,",
    "ef",
    "bf,",
    "f",
]
