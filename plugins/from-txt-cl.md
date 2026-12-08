# from-txt-cl

* generates: adc.api.AudioClassificationData

Loads the audio classification from the associated .txt file. Speaker information can be loaded from a companion file by supplying a speaker suffix.

```
usage: from-txt-cl [-h] [-l {DEBUG,INFO,WARNING,ERROR,CRITICAL}]
                   [-N LOGGER_NAME] [-i [INPUT ...]] [-I [INPUT_LIST ...]]
                   [--resume_from RESUME_FROM] [--rel_path REL_PATH]
                   [--speaker_suffix SPEAKER_SUFFIX]
                   [--speaker_key SPEAKER_KEY] [--annotations_only]

Loads the audio classification from the associated .txt file. Speaker
information can be loaded from a companion file by supplying a speaker suffix.

options:
  -h, --help            show this help message and exit
  -l {DEBUG,INFO,WARNING,ERROR,CRITICAL}, --logging_level {DEBUG,INFO,WARNING,ERROR,CRITICAL}
                        The logging level to use. (default: WARN)
  -N LOGGER_NAME, --logger_name LOGGER_NAME
                        The custom name to use for the logger, uses the plugin
                        name by default (default: None)
  -i [INPUT ...], --input [INPUT ...]
                        Path to the .txt file(s) to read; glob syntax is
                        supported; Supported variables: {HOME}, {CWD}, {TMP}
                        (default: None)
  -I [INPUT_LIST ...], --input_list [INPUT_LIST ...]
                        Path to the text file(s) listing the report files to
                        use; Supported variables: {HOME}, {CWD}, {TMP}
                        (default: None)
  --resume_from RESUME_FROM
                        Glob expression matching the file to resume from,
                        e.g., '*/012345.txt' (default: None)
  --rel_path REL_PATH   The relative path to the audio files. (default: .)
  --speaker_suffix SPEAKER_SUFFIX
                        The file suffix for the companion files that contains
                        the speaker, e.g., '.speaker'. (default: None)
  --speaker_key SPEAKER_KEY
                        The key in the meta-data with the speaker name/ID.
                        (default: speaker)
  --annotations_only    Reads only the annotations. (default: False)
```

Available variables:

* `{HOME}`: The home directory of the current user.
* `{CWD}`: The current working directory.
* `{TMP}`: The temp directory.
