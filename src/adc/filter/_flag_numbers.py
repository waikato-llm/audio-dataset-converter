import argparse
import re
from typing import List

from kasperl.api import make_list, flatten_list, safe_deepcopy
from seppl.io import BatchFilter
from wai.logging import LOGGING_WARNING

from adc.api import AudioData, SpeechData


class FlagNumbers(BatchFilter):
    """
    Identifies numbers in text and stores the count in the meta-data.
    """

    def __init__(self, metadata_key: str = None,
                 logger_name: str = None, logging_level: str = LOGGING_WARNING):
        """
        Initializes the filter.

        :param metadata_key: the key in the meta-data for storing the count
        :type metadata_key: str
        :param logger_name: the name to use for the logger
        :type logger_name: str
        :param logging_level: the logging level to use
        :type logging_level: str
        """
        super().__init__(logger_name=logger_name, logging_level=logging_level)
        self.metadata_key = metadata_key

    def name(self) -> str:
        """
        Returns the name of the handler, used as sub-command.

        :return: the name
        :rtype: str
        """
        return "flag-numbers"

    def description(self) -> str:
        """
        Returns a description of the handler.

        :return: the description
        :rtype: str
        """
        return "Identifies numbers in text and stores the count in the meta-data."

    def accepts(self) -> List:
        """
        Returns the list of classes that are accepted.

        :return: the list of classes
        :rtype: list
        """
        return [AudioData]

    def generates(self) -> List:
        """
        Returns the list of classes that get produced.

        :return: the list of classes
        :rtype: list
        """
        return [SpeechData]

    def _create_argparser(self) -> argparse.ArgumentParser:
        """
        Creates an argument parser. Derived classes need to fill in the options.

        :return: the parser
        :rtype: argparse.ArgumentParser
        """
        parser = super()._create_argparser()
        parser.add_argument("-k", "--metadata_key", type=str, help="The key in the meta-data to store how many numbers were counted.", default="number-count", required=False)
        return parser

    def _apply_args(self, ns: argparse.Namespace):
        """
        Initializes the object with the arguments of the parsed namespace.

        :param ns: the parsed arguments
        :type ns: argparse.Namespace
        """
        super()._apply_args(ns)
        self.metadata_key = ns.metadata_key

    def initialize(self):
        """
        Initializes the processing, e.g., for opening files or databases.
        """
        super().initialize()
        if self.metadata_key is None:
            self.metadata_key = "number-count"

    def _do_process(self, data):
        """
        Processes the data record(s).

        :param data: the record(s) to process
        :return: the potentially updated record(s)
        """
        result = []
        for item in make_list(data):
            numbers = re.findall(r'\d+(?:\.\d+)?', item.annotation)
            item_new = item.duplicate()
            if item_new.has_metadata():
                meta = safe_deepcopy(item_new.get_metadata())
            else:
                meta = dict()
            meta[self.metadata_key] = len(numbers)
            item_new.set_metadata(meta)
            if len(numbers) > 0:
                self.logger().info("%s: # numbers: %d" % (item.audio_name, len(numbers)))
            result.append(item_new)

        return flatten_list(result)
