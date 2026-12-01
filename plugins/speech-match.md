# speech-match

* accepts: adc.api.SpeechData
* generates: adc.api.SpeechData

Applies the regular expression to the speech text and sets the specified meta-data field with the match result.

```
usage: speech-match [-h] [-l {DEBUG,INFO,WARNING,ERROR,CRITICAL}]
                    [-N LOGGER_NAME] [--skip] -r REGEXP -k METADATA_KEY
                    [--lowercase]

Applies the regular expression to the speech text and sets the specified meta-
data field with the match result.

options:
  -h, --help            show this help message and exit
  -l {DEBUG,INFO,WARNING,ERROR,CRITICAL}, --logging_level {DEBUG,INFO,WARNING,ERROR,CRITICAL}
                        The logging level to use. (default: WARN)
  -N LOGGER_NAME, --logger_name LOGGER_NAME
                        The custom name to use for the logger, uses the plugin
                        name by default (default: None)
  --skip                Disables the plugin, removing it from the pipeline.
                        (default: False)
  -r REGEXP, --regexp REGEXP
                        The regular expression apply to the speech for
                        matching. (default: None)
  -k METADATA_KEY, --metadata_key METADATA_KEY
                        The key in the meta-data to store the match result
                        under. (default: None)
  --lowercase           Whether to convert the speech to lowercase before
                        applying the regexp. (default: False)
```
