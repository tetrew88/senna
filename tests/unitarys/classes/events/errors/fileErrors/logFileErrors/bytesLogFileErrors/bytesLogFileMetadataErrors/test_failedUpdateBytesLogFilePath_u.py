"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFilePath
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFilePath, FailedUpdateLogFilePath, BytesLogFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "bytesLogFileMetadataError",
        "event": "failed update bytes log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file path error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file path error"
    }
