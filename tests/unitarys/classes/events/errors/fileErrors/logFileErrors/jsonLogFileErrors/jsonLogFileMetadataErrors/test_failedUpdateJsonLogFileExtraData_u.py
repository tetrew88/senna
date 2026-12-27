"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileExtraData
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileExtraData, FailedUpdateLogFileExtraData, JsonLogFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "jsonLogFileMetadataError",
        "event": "failed update json log file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file extra data error"
    }
