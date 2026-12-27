"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.logFileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileMetadataError
    target = LogFileTarget()
    mothers = (FileMetadataError, LogFileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "logFileMetadataError",
        "event": "log file metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file metadata error",
        "classDescription": "class contained all basic information/functinality of all log file metadata error of the core"
    }
