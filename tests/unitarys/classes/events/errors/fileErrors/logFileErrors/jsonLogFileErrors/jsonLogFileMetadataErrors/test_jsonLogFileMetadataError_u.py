"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.jsonLogFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileMetadataError
    target = JsonLogFileTarget()
    mothers = (JsonFileMetadataError, LogFileMetadataError, JsonLogFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "jsonLogFileMetadataError",
        "event": "json log file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file metadata error",
        "classDescription": "class contained all basic information/functinality of all json log file metadata error of the core"
    }
