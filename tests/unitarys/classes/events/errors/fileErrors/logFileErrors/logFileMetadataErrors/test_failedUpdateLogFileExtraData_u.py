"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileExtraData
    target = LogFileTarget()
    mothers = (FailedUpdateFileExtraData, LogFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "logFileMetadataError",
        "event": "failed update log file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update log file extra data error"
    }
