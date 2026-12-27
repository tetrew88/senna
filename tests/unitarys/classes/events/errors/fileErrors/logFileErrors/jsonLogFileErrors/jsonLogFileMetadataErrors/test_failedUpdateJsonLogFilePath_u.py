"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFilePath
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFilePath, FailedUpdateLogFilePath, JsonLogFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "jsonLogFileMetadataError",
        "event": "failed update json log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file path error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file path error"
    }
