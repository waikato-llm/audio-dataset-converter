# from-adams-cl

* generates: adc.api.AudioClassificationData

Loads the audio classification from the specified class field in the associated .report file.

```
usage: from-adams-cl [-h] [-l {DEBUG,INFO,WARNING,ERROR,CRITICAL}]
                     [-N LOGGER_NAME] [-i [INPUT ...]] [-I [INPUT_LIST ...]]
                     [--resume_from RESUME_FROM] -c FIELD [--annotations_only]

Loads the audio classification from the specified class field in the
associated .report file.

options:
  -h, --help            show this help message and exit
  -l {DEBUG,INFO,WARNING,ERROR,CRITICAL}, --logging_level {DEBUG,INFO,WARNING,ERROR,CRITICAL}
                        The logging level to use. (default: WARN)
  -N LOGGER_NAME, --logger_name LOGGER_NAME
                        The custom name to use for the logger, uses the plugin
                        name by default (default: None)
  -i [INPUT ...], --input [INPUT ...]
                        Path to the report file(s) to read; glob syntax is
                        supported; Supported variables: {HOME}, {CWD}, {TMP}
                        (default: None)
  -I [INPUT_LIST ...], --input_list [INPUT_LIST ...]
                        Path to the text file(s) listing the report files to
                        use; Supported variables: {HOME}, {CWD}, {TMP}
                        (default: None)
  --resume_from RESUME_FROM
                        Glob expression matching the file to resume from,
                        e.g., '*/012345.report' (default: None)
  -c FIELD, --class_field FIELD
                        The report field containing the audio classification
                        label (default: None)
  --annotations_only    Reads only the annotations. (default: False)
```

Available variables:

* `{HOME}`: The home directory of the current user.
* `{CWD}`: The current working directory.
* `{TMP}`: The temp directory.
