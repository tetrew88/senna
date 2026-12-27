"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.jsonLogFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileStorageError
    target = JsonLogFileTarget()
    mothers = (JsonFileStorageError, LogFileStorageError, JsonLogFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "jsonLogFileStorageError",
        "event": "json log file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file storage error",
        "classDescription": "class contained all basic information/functinality of all json log file storage error of the core"
    }
