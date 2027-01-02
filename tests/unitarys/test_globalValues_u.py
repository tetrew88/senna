"""extra import"""
import ast
import hashlib
import importlib
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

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
                system values
                process values
                application values
                widget values
                home page values
                web values
                mod values
                network values
                message values
                secret key values
                network server values
                monitor values
                values shared by the classes
                files of the values
                user right values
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
        assert globalValues.CODE_TIMEOUT == 408
        assert globalValues.CODE_CONFLICT == 409
        assert globalValues.CODE_EXPIRED == 410
        assert globalValues.CODE_UNKNOWN_FORMAT == 415
        assert globalValues.CODE_NOT_CONFORM == 422
        assert globalValues.CODE_LOCKED == 423
        assert globalValues.CODE_FAILURE == 500
        assert globalValues.CODE_INSUFFICIENT_STORAGE == 507

    def test_time_values(self):
        assert timedelta(minutes=1).total_seconds() == globalValues.SECONDS_PER_MINUTE
        assert timedelta(hours=1).total_seconds() == globalValues.SECONDS_PER_HOUR
        assert timedelta(days=1).total_seconds() == globalValues.SECONDS_PER_DAY
        assert globalValues.UTC_EPOCH == datetime(1970, 1, 1, tzinfo=timezone.utc)
        assert globalValues.LOCAL_DATETIME_KEYS == {
            "strInstantiationDatetime": "instantiationDatetimeIsoFormat",
            "strLastModificationDatetime": "lastModificationDatetimeIsoFormat",
            "strEventDatetime": "eventDatetimeIsoFormat",
            "strMessageDatetime": "messageDatetimeIsoFormat"
        }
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
        assert globalValues.MAX_LOG_SIZE == 5 * 1024 * 1024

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

    def test_system_values(self):
        assert globalValues.PROCESSOR_MEASURE_DURATION == 0.1
        assert globalValues.MACOS_COMMAND_TIMEOUT == 5
        assert globalValues.MEMORY_FACTOR == 1024
        assert globalValues.MEMORY_UNITS == ["B", "KB", "MB", "GB", "TB", "PB"]
        assert globalValues.NETWORK_TEST_ADDRESS == "192.0.2.1"
        assert globalValues.NETWORK_TEST_PORT == 80
        assert globalValues.EMPTY_MAC_ADDRESS == "00:00:00:00:00:00"
        assert globalValues.PROCESSOR_SENSOR_NAMES == ["coretemp", "k10temp", "cpu_thermal", "cpu-thermal"]
        assert globalValues.PROCESSOR_FILE_PATH == "/proc/cpuinfo"
        assert globalValues.MODEL_FILE_PATH == "/proc/device-tree/model"
        assert globalValues.COMPATIBLE_FILE_PATH == "/proc/device-tree/compatible"
        assert globalValues.RASPBERRY_SYSTEM_FILE_PATH == "/etc/rpi-issue"

    def test_process_values(self):
        assert globalValues.UNKNOWN_PROCESS_PID == -1
        assert globalValues.PROCESS_STOP_TIMEOUT == 10
        assert globalValues.PROCESS_SUSPENSION_TIMEOUT == 1
        assert globalValues.PROCESS_CHECK_INTERVAL == 0.05
        assert globalValues.WINDOWS_COMMAND_TIMEOUT == 5
        assert globalValues.MAX_ENDED_PROCESSES == 100
        assert globalValues.SUSPENDED_PROCESS_STATUS == ["stopped", "suspended", "tracing-stop"]
        assert globalValues.ENDED_PROCESS_STATUS == ["zombie", "dead"]
        assert globalValues.WINDOWS_SCRIPT_EXTENSIONS == (".bat", ".cmd")
        assert globalValues.PROTECTED_PROCESS_PIDS == {"Windows": 4, "Linux": 2, "Darwin": 1}
        assert globalValues.LINUX_KERNEL_PID == 2
        assert globalValues.BOOT_ID_FILE_PATH == "/proc/sys/kernel/random/boot_id"
        assert globalValues.SENNA_PROCESS_MARK == "SENNA_PROCESS_MARK"
        assert globalValues.MAX_PROGRAM_NAME_LENGTH == 100
        assert globalValues.GENERIC_PROGRAM_FILE_NAMES == ["main", "__main__"]
        assert globalValues.BASIC_PROGRAM_NAME == "senna"

        # the names are compared in lower case
        for systemName in globalValues.PROTECTED_PROCESS_PIDS:
            for processName in globalValues.PROTECTED_PROCESS_NAMES[systemName]:
                assert processName == processName.lower()

    def test_application_values(self):
        assert globalValues.APPLICATION_SHEET_FILE_NAME == "application.json"
        assert globalValues.MAX_APPLICATION_SHEET_SIZE == 65536
        assert globalValues.BASIC_APPLICATION_VERSION == "1.0.0"
        assert globalValues.BASIC_APPLICATION_START_FILE == "main.py"
        assert globalValues.MAX_APPLICATION_TEXT_LENGTH == 100
        assert globalValues.MAX_APPLICATION_DESCRIPTION_LENGTH == 1000
        assert globalValues.APPLICATION_DATA_FOLDER_NAME == "data"
        assert globalValues.LAUNCHERS_FOLDER_NAME == "launchers"
        assert globalValues.APPLICATION_LAUNCHER_FILE_NAME == "applicationLauncher.py"
        assert globalValues.SENNA_USER_FOLDER_NAME == ".senna"
        assert globalValues.APPLICATION_STOP_CHECK_INTERVAL == 0.5
        assert globalValues.APPLICATION_STATES == ["stopped", "running", "crashed"]
        assert (globalValues.APPLICATION_SUCCESS_CODE, globalValues.APPLICATION_FAILURE_CODE, globalValues.APPLICATION_REFUSED_CODE) == (0, 1, 2)

    def test_widget_values(self):
        assert globalValues.WIDGET_ADDRESS == "127.0.0.1"
        assert globalValues.APPLICATION_WIDGET_FILE_NAME == "application.widget.json"
        assert (globalValues.WIDGET_KEY_SIZE, globalValues.WIDGET_FILE_PERMISSIONS) == (32, 0o600)

    def test_home_values(self):
        # a page always has its first choice, and each color can be read by the theme
        assert globalValues.HOME_CHOICES["page"] in globalValues.HOME_PAGES
        assert globalValues.GRAPHIC_MENU_NAME not in globalValues.HOME_PAGES
        assert all(len(color) == 7 and color[0] == "#" for color in globalValues.HOME_COLORS)
        assert (len(globalValues.HOME_DAYS), len(globalValues.HOME_MONTHS)) == (7, 12)
        assert list(globalValues.HOME_MESSAGE_ICONS) == globalValues.NOTIFICATION_LEVELS

    def test_notification_values(self):
        # the home page shows each level with the color of its banner
        assert set(globalValues.GRAPHIC_ALERT_LEVELS) == set(globalValues.NOTIFICATION_LEVELS) - {globalValues.NOTIFICATION_LEVEL_INFORMATION}
        assert set(globalValues.HOME_PAGES_RIGHTS) <= set(globalValues.HOME_PAGES)
        assert 0 < globalValues.HOME_UNREAD_NOTIFICATIONS_COUNT < globalValues.HOME_NOTIFICATIONS_COUNT <= globalValues.MAX_NOTIFICATIONS

    def test_web_values(self):
        # closed by default: only the computer itself
        assert globalValues.WEB_LOCAL_ADDRESS == "127.0.0.1"
        assert globalValues.WEB_FILE_PERMISSIONS == 0o600
        assert globalValues.WEB_PICTURE_MARK != globalValues.WEB_TEXT_MARK
        # the password created by senna is long enough
        assert globalValues.WEB_PASSWORD_GROUPS * globalValues.WEB_PASSWORD_GROUP_SIZE >= 8

    def test_mod_values(self):
        assert globalValues.SENNA_VERSION == "1.0.0"
        assert globalValues.MOD_SHEET_FILE_NAME == "mod.json"
        assert (globalValues.BASIC_MOD_VERSION, globalValues.BASIC_MOD_START_FILE, globalValues.BASIC_MOD_SENNA_VERSION) == ("1.0.0", "main.py", "1.0.0")
        assert globalValues.MAX_REQUIRED_MODS == 100
        assert globalValues.MOD_LOG_FILE_NAME == "mod.log"
        assert globalValues.MOD_AUTHORIZATIONS_FILE_NAME == "modAuthorizations.json"
        assert globalValues.MOD_MODULE_PREFIX.isidentifier() == True
        assert globalValues.MOD_STATES == ["disabled", "enabled", "crashed"]

    def test_network_values(self):
        assert globalValues.UNKNOWN_NETWORK_PORT == -1
        assert globalValues.MAX_NETWORK_PORT == 65535
        assert globalValues.LOCAL_NETWORK_ADDRESS == "127.0.0.1"
        assert globalValues.MAX_HOST_LENGTH == 253
        assert [globalValues.NETWORK_CONNECTION_TIMEOUT, globalValues.NETWORK_WAIT_TIMEOUT, globalValues.NETWORK_TRANSFER_TIMEOUT] == [5.0, 10.0, 10.0]
        assert globalValues.MAX_NETWORK_TIMEOUT == globalValues.SECONDS_PER_DAY
        assert globalValues.MAX_NETWORK_DATA_SIZE == 1024 * 1024
        assert globalValues.MAX_WAITING_CONNECTIONS == 16
        assert [globalValues.NETWORK_KEEPALIVE_DELAY, globalValues.NETWORK_KEEPALIVE_INTERVAL, globalValues.NETWORK_KEEPALIVE_COUNT] == [30, 10, 3]
        assert [globalValues.NETWORK_CONNECTED, globalValues.NETWORK_REFUSED, globalValues.NETWORK_TIMEOUT, globalValues.NETWORK_UNREACHABLE, globalValues.NETWORK_UNKNOWN_HOST] == ["connected", "refused", "timeout", "unreachable", "unknownHost"]

        # the biggest data can be written in the size sent before it
        assert globalValues.MAX_NETWORK_DATA_SIZE < 256 ** globalValues.NETWORK_SIZE_LENGTH

    def test_message_values(self):
        assert hashlib.new(globalValues.MESSAGE_SIGNATURE_ALGORITHM).digest_size * 2 == globalValues.MESSAGE_SIGNATURE_LENGTH
        assert globalValues.SECRET_KEY_SIZE * 2 >= globalValues.MIN_SECRET_KEY_LENGTH
        assert [globalValues.SECRET_KEY_SIZE, globalValues.MIN_SECRET_KEY_LENGTH] == [32, 32]
        assert timedelta(minutes=5).total_seconds() == globalValues.MAX_MESSAGE_AGE

    def test_secret_key_values(self):
        assert [globalValues.SECRET_KEY_DIRECTORY_NAME, globalValues.SECRET_KEY_FILE_NAME, globalValues.MAX_SECRET_KEY_FILE_SIZE] == [".senna", "secret.key", 4096]
        assert [globalValues.SECRET_KEY_FINGERPRINT_LENGTH, globalValues.SECRET_KEY_FINGERPRINT_GROUP] == [8, 4]
        assert [globalValues.SECRET_KEY_FILE_PERMISSIONS, globalValues.SECRET_KEY_DIRECTORY_PERMISSIONS] == [0o600, 0o700]

        # the permissions of the file and of its folder give nothing to the other users
        assert (globalValues.SECRET_KEY_FILE_PERMISSIONS | globalValues.SECRET_KEY_DIRECTORY_PERMISSIONS) & globalValues.OTHER_USERS_PERMISSIONS_MASK == 0

        # the fingerprint must not use the same text as the encryption
        assert globalValues.SECRET_KEY_FINGERPRINT_PURPOSE != globalValues.ENCRYPTION_KEY_PURPOSE

        # numbers and names chosen by Windows
        assert globalValues.WINDOWS_TRUSTED_ACCOUNTS == ["SY", "BA", "LA", "OW"]
        assert [globalValues.WINDOWS_TOKEN_QUERY, globalValues.WINDOWS_TOKEN_USER, globalValues.WINDOWS_FILE_OBJECT] == [8, 1, 1]
        assert [globalValues.WINDOWS_OWNER_INFORMATION, globalValues.WINDOWS_PERMISSIONS_INFORMATION, globalValues.WINDOWS_PROTECTED_PERMISSIONS_INFORMATION] == [1, 4, 2147483648]

    def test_network_server_values(self):
        assert 0 < globalValues.NETWORK_SERVER_PORT <= globalValues.MAX_NETWORK_PORT
        assert [globalValues.NETWORK_SERVER_PORT, globalValues.MAX_NETWORK_SERVER_CLIENTS, globalValues.MAX_NETWORK_NAME_LENGTH] == [25050, 32, 100]
        assert [globalValues.NETWORK_IDENTIFICATION_TIMEOUT, globalValues.NETWORK_SERVER_LISTEN_INTERVAL, globalValues.NETWORK_SERVER_PAUSE] == [10.0, 0.5, 0.05]
        assert [globalValues.NETWORK_SERVER_STOP_TIMEOUT, globalValues.NETWORK_SERVER_START_MARGIN] == [15, 1.0]
        assert len({globalValues.CLIENT_IDENTIFICATION_SUBJECT, globalValues.CLIENT_ACCEPTED_SUBJECT, globalValues.NETWORK_EVENT_SUBJECT}) == 3

    def test_monitor_values(self):
        assert globalValues.MONITOR_INTERVAL == 5.0
        assert globalValues.MONITOR_STOP_TIMEOUT == 10
        assert globalValues.MONITOR_WAIT_INTERVAL == 0.5
        assert globalValues.MAX_PROCESS_RESTARTS == 5
        assert timedelta(minutes=10).total_seconds() == globalValues.PROCESS_RESTART_PERIOD
        assert [globalValues.PROCESS_WAITING, globalValues.PROCESS_RUNNING, globalValues.PROCESS_CRASHED, globalValues.PROCESS_STOPPED, globalValues.PROCESS_ABANDONED] == ["waiting", "running", "crashed", "stopped", "abandoned"]
        assert [globalValues.PROCESSOR_USAGE_LIMIT, globalValues.RAM_USAGE_LIMIT, globalValues.STOCKAGE_USAGE_LIMIT, globalValues.PROCESSOR_TEMPERATURE_LIMIT] == [90.0, 90.0, 90.0, 75.0]
        assert [globalValues.PROCESSOR_USAGE_NORMAL_LIMIT, globalValues.RAM_USAGE_NORMAL_LIMIT, globalValues.STOCKAGE_USAGE_NORMAL_LIMIT, globalValues.PROCESSOR_TEMPERATURE_NORMAL_LIMIT] == [80.0, 85.0, 85.0, 70.0]
        assert [globalValues.RAM_FULL_LIMIT, globalValues.STOCKAGE_FULL_LIMIT] == [99.0, 99.0]
        assert timedelta(minutes=1).total_seconds() == globalValues.PROCESSOR_OVERLOAD_DURATION
        assert [globalValues.ALERT_STARTED, globalValues.ALERT_ENDED, globalValues.ALERT_UNCHANGED] == ["started", "ended", "unchanged"]
        assert len({globalValues.PROCESSOR_USAGE_ALERT, globalValues.PROCESSOR_TEMPERATURE_ALERT, globalValues.RAM_USAGE_ALERT, globalValues.RAM_FULL_ALERT, globalValues.STOCKAGE_USAGE_ALERT, globalValues.STOCKAGE_FULL_ALERT}) == 6

    def test_values_shared_by_the_classes(self):
        assert MainClass().sourceName == globalValues.BASIC_SOURCE_NAME
        assert Error().sourceName == globalValues.BASIC_SOURCE_NAME
        assert LogFileTool.create_log_entry("message")["level"] == globalValues.BASIC_LOG_LEVEL

        for level in range(globalValues.LEVEL_DEFAULT, globalValues.LEVEL_HIGH + 1):
            assert MainClass(priority=level).priority == level

        with self.assertRaises(TypeError):
            MainClass(priority=globalValues.LEVEL_HIGH + 1)

    def test_files_of_the_values(self):
        valuesFolder = Path(globalValues.__file__).parent
        names = []

        for path in sorted(valuesFolder.glob("*.py")):
            if path.name != "__init__.py":
                valuesFile = importlib.import_module("globalValues." + path.stem)

                for instruction in ast.parse(path.read_text(encoding=globalValues.BYTES_ENCODING)).body:
                    if isinstance(instruction, ast.Assign):
                        name = instruction.targets[0].id
                        names.append(name)

                        # a file forgotten in __init__.py would not give its values to the classes
                        assert getattr(globalValues, name) is getattr(valuesFile, name)

        # the same name in two files: the last one would replace the other
        assert len(names) == len(set(names))

    def test_user_right_values(self):
        for name, values in globalValues.USER_RIGHTS.items():
            assert name.isidentifier() and 0 < len(values["text"]) <= globalValues.MAX_USER_RIGHT_TEXT_LENGTH, name
            assert set(values["categories"]) <= {"Invited", "SuperUser"}, name
            # what a guest can do, an inhabitant can do it too
            assert "Invited" not in values["categories"] or "SuperUser" in values["categories"], name

        # each constant has its right
        constants = [getattr(globalValues, name) for name in dir(globalValues) if name.startswith("USER_RIGHT_") and name not in ["USER_RIGHT_ALLOWED", "USER_RIGHT_REFUSED", "USER_RIGHT_DEFAULT"]]
        assert sorted(constants) == sorted(globalValues.USER_RIGHTS)
        assert all(globalValues.USER_RIGHTS[name]["categories"] == [] for name in globalValues.USER_RIGHTS_FOR_ADMIN)
        assert set(globalValues.USER_RIGHTS_OF_CONTROL) | set(globalValues.HOME_AUTOMATION_ROLES_RIGHTS.values()) == set(globalValues.USER_RIGHTS_OF_CONTROL)
        assert set(globalValues.HOME_AUTOMATION_ROLES_RIGHTS) <= set(globalValues.HOME_AUTOMATION_ROLES)

    def test_person_values(self):
        for name, relation in globalValues.PERSON_RELATIONS.items():
            # the inverse of the inverse is the relation itself
            assert globalValues.PERSON_RELATIONS[relation["inverse"]]["inverse"] == name

        for name, preference in globalValues.PERSON_PREFERENCES.items():
            assert name not in globalValues.PERSON_INFORMATIONS
            assert preference["group"] in globalValues.PERSON_PREFERENCE_GROUPS and preference["kind"] in globalValues.PERSON_PREFERENCE_KINDS, name
            assert ("choices" in preference) == (preference["kind"] in ["choice", "choices"]), name

        assert set(globalValues.PERSON_LOCAL_INFORMATIONS) <= set(globalValues.PERSON_INFORMATIONS)
        assert globalValues.USER_RIGHTS_AGES == sorted(globalValues.USER_RIGHTS_AGES) and globalValues.USER_RIGHTS_AGES[0] == 0
