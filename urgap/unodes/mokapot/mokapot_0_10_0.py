"""Urgap mokapot_0_10_0 wrapper."""

import logging

import urgap


class Mokapot(urgap.unode.UNodeBase):
    """Mokapot is a tool that uses semi-supervised learning to detect peptides from proteomics experiments. it takes putative peptide-spectrum matches (PSMS) as an input and rescores them which provides confidence estimate. these estimates are values such as q and posterior error probability, and is provided in a txt file post-running."""

    META_INFO = {
        "name": "Mokapot",
        "versions": [{"version": "0.10.0", "exe_path": "$mokapot"}],
        "wrapper_version": {"major":1, "minor":0, "patch": 0},
        "parameters_not_triggering_rerun": [],
        "engine": None,
        "input_uftypes": {
            urgap.uftypes.proteomics.converter.PYIOHAT_CSV: {"min": 0, "max": -1},
        },
        "output_uftypes": {
            urgap.uftypes.proteomics.validator.MOKAPOT_PSMS: {"min": 1, "max": 1},
            urgap.uftypes.proteomics.validator.MOKAPOT_PEPTIDES: {"min": 1, "max": 1}
        },
        "engine_type": ("validation", "proteomics"),
        "citation": "TODO",
    }

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)

    def preflight(self, utrace: urgap.UTrace) -> urgap.UTrace:
        """TODO: short docstring."""
        # the planned PSMs path 
        psms_out = utrace.output_files.get_path_objects_by_uftype(
            urgap.uftypes.proteomics.validator.MOKAPOT_PSMS,
        )[0]
        # path for peptides
        peptides_out = utrace.output_files.get_path_objects_by_uftype(
            urgap.uftypes.proteomics.validator.MOKAPOT_PEPTIDES,
        )[0]

        # logging.info both, with f-strings
        logging.info(f"PSMs output: {psms_out}")
        logging.info(f"Peptides output: {peptides_out}")

        # utrace.urun_dict.command_list
        root = psms_out.name.removesuffix(urgap.uftypes.proteomics.validator.MOKAPOT_PSMS)
        folder = psms_out.parent
        utrace.urun_dict.command_list = [
            str(self.exe_path),
            "/shared/rc/proteome/urgap/cody/scratch/mokapot_src/data/phospho_rep1.pin",
             "-d",
             str(folder),
             "-r",
             root,
             "--seed",
             "42"
        ]
        #       exe, hardcoded PIN path, -d, folder, -r, root, --seed, 42
        return utrace

    def postflight(
            self,
            utrace: urgap.UTrace,
    ) -> urgap.UTrace:
        """no-op"""
        return utrace
