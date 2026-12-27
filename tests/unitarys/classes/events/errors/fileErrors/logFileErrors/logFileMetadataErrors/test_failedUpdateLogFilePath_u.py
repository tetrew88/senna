"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFilePath
    target = LogFileTarget()
    mothers = (FailedUpdateFilePath, LogFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "logFileMetadataError",
        "event": "failed update log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file path error",
        "classDescription": "class contained all basic information/functinality of a failed update log file path error"
    }
