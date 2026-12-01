import argparse
import re
from typing import List

from kasperl.api import make_list, flatten_list, safe_deepcopy
from seppl.io import BatchFilter
from wai.logging import LOGGING_WARNING

from adc.api import SpeechData


class SpeechMatch(BatchFilter):
    """
    Applies the regular expression to the speech text and sets the specified meta-data field with the match result.
    """

    def __init__(self, regexp: str = None, metadata_key: str = None, lowercase: bool = None,
                 logger_name: str = None, logging_level: str = LOGGING_WARNING):
        """
        Initializes the filter.

        :param regexp: the regular expression to apply to speech for matching
        :type regexp: str
        :param metadata_key: the metadata key to store the extracted substring under
        :type metadata_key: str
        :param lowercase: whether to convert the speech to lowercase before applying the regexp
        :type lowercase: bool
        :param logger_name: the name to use for the logger
        :type logger_name: str
        :param logging_level: the logging level to use
        :type logging_level: str
        """
        super().__init__(logger_name=logger_name, logging_level=logging_level)
        self.regexp = regexp
        self.metadata_key = metadata_key
        self.lowercase = lowercase
        self._pattern = None

    def name(self) -> str:
        """
        Returns the name of the handler, used as sub-command.

        :return: the name
        :rtype: str
        """
        return "speech-match"

    def description(self) -> str:
        """
        Returns a description of the handler.

        :return: the description
        :rtype: str
        """
        return "Applies the regular expression to the speech text and sets the specified meta-data field with the match result."

    def accepts(self) -> List:
        """
        Returns the list of classes that are accepted.

        :return: the list of classes
        :rtype: list
        """
        return [SpeechData]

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
        parser.add_argument("-r", "--regexp", type=str, help="The regular expression apply to the speech for matching.", default=None, required=True)
        parser.add_argument("-k", "--metadata_key", type=str, help="The key in the meta-data to store the match result under.", default=None, required=True)
        parser.add_argument("--lowercase", action="store_true", help="Whether to convert the speech to lowercase before applying the regexp.")
        return parser

    def _apply_args(self, ns: argparse.Namespace):
        """
        Initializes the object with the arguments of the parsed namespace.

        :param ns: the parsed arguments
        :type ns: argparse.Namespace
        """
        super()._apply_args(ns)
        self.regexp = ns.regexp
        self.metadata_key = ns.metadata_key
        self.lowercase = ns.lowercase

    def initialize(self):
        """
        Initializes the processing, e.g., for opening files or databases.
        """
        super().initialize()
        if self.regexp is None:
            raise Exception("No regexp provided!")
        self._pattern = re.compile(self.regexp)
        if self.metadata_key is None:
            raise Exception("No meta-data key provided!")
        if self.lowercase is None:
            self.lowercase = False

    def _do_process(self, data):
        """
        Processes the data record(s).

        :param data: the record(s) to process
        :return: the potentially updated record(s)
        """
        result = []
        for item in make_list(data):
            if item.has_metadata():
                meta = safe_deepcopy(item.get_metadata())
            else:
                meta = dict()
            if item.has_annotation():
                annotation = item.annotation
                if self.lowercase:
                    annotation = annotation.lowercase()
                match = self._pattern.search(annotation)
                found = match is not None
            else:
                found = False
            self.logger().info("%s: %s" % (item.audio_name, str(found)))
            meta[self.metadata_key] = found
            item_new = item.duplicate(metadata=meta)
            result.append(item_new)

        return flatten_list(result)
