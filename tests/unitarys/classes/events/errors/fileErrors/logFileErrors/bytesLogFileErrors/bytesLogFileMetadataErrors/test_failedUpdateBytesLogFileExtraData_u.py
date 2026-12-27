"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileExtraData
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileExtraData, FailedUpdateLogFileExtraData, BytesLogFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "bytesLogFileMetadataError",
        "event": "failed update bytes log file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file extra data error"
    }
