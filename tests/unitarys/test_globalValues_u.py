"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone

"""core imports"""
import globalValues
from classes.events.errors.error import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from classes.tools.timeTools.timeTool import *

class Test_globalValues_u(unittest.TestCase):
    """
        testing class of the globalValues

            test list:
                language and encoding values
                class values
                level values
                error code values
                time values
                file and folder values
                log values
                bytes file values
                values shared by the classes
    """

    def test_language_and_encoding_values(self):
        assert globalValues.LANGUAGE == "fr"
        assert "été 日本".encode(globalValues.BYTES_ENCODING).decode(globalValues.BYTES_ENCODING) == "été 日本"

    def test_class_values(self):
        assert globalValues.BASIC_SOURCE_NAME == "senna core"
        assert globalValues.NOT_CONFORM_TEXT == "class not conform"

    def test_level_values(self):
        assert [globalValues.LEVEL_DEFAULT, globalValues.LEVEL_LOW, globalValues.LEVEL_MEDIUM, globalValues.LEVEL_HIGH] == [0, 1, 2, 3]

    def test_error_code_values(self):
        assert globalValues.CODE_BAD_REQUEST == 400
        assert globalValues.CODE_ACCESS_DENIED == 403
        assert globalValues.CODE_NOT_FOUND == 404
        assert globalValues.CODE_CONFLICT == 409
        assert globalValues.CODE_EXPIRED == 410
        assert globalValues.CODE_UNKNOWN_FORMAT == 415
        assert globalValues.CODE_NOT_CONFORM == 422
        assert globalValues.CODE_LOCKED == 423
        assert globalValues.CODE_FAILURE == 500

    def test_time_values(self):
        assert timedelta(minutes=1).total_seconds() == globalValues.SECONDS_PER_MINUTE
        assert timedelta(hours=1).total_seconds() == globalValues.SECONDS_PER_HOUR
        assert timedelta(days=1).total_seconds() == globalValues.SECONDS_PER_DAY
        assert globalValues.UTC_EPOCH == datetime(1970, 1, 1, tzinfo=timezone.utc)
        assert globalValues.TEXT_FORMATS == ["short", "medium", "long", "full"]

    def test_file_and_folder_values(self):
        assert globalValues.FILE_CHUNK_SIZE == 8192
        assert globalValues.PERMISSIONS_MASK == 0o777
        assert globalValues.WINDOWS_JUNCTION_TAG == 0xA0000003
        assert globalValues.TEXT_BOM.encode(globalValues.BYTES_ENCODING) == b"\xef\xbb\xbf"
        assert globalValues.JSON_INDENT == 4

    def test_log_values(self):
        assert globalValues.LOG_LEVELS == ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        assert globalValues.BASIC_LOG_LEVEL in globalValues.LOG_LEVELS
        assert globalValues.MINIMUM_LOG_LEVEL in globalValues.LOG_LEVELS
        assert globalValues.MAX_LOG_ARCHIVES == 5

    def test_bytes_file_values(self):
        assert globalValues.BYTES_SAMPLE_SIZE == 8192
        assert globalValues.BYTES_BINARY_CHARACTERS.isdisjoint(b"text\t\r\n")
        assert 0 in globalValues.BYTES_BINARY_CHARACTERS
        assert b"\xef\xbb\xbf" in globalValues.BYTES_TEXT_MARKS

        for formatName, signature in globalValues.BYTES_FORMAT_SIGNATURES:
            assert isinstance(formatName, str)
            for position, awaitedBytes in signature:
                assert position >= 0
                assert isinstance(awaitedBytes, bytes)

    def test_values_shared_by_the_classes(self):
        assert MainClass().sourceName == globalValues.BASIC_SOURCE_NAME
        assert Error().sourceName == globalValues.BASIC_SOURCE_NAME
        assert LogFileTool.create_log_entry("message")["level"] == globalValues.BASIC_LOG_LEVEL

        for level in range(globalValues.LEVEL_DEFAULT, globalValues.LEVEL_HIGH + 1):
            assert MainClass(priority=level).priority == level

        with self.assertRaises(TypeError):
            MainClass(priority=globalValues.LEVEL_HIGH + 1)
