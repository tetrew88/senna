"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileSourceName
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileSourceName, FailedUpdateLogFileSourceName, BytesLogFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "bytesLogFileMetadataError",
        "event": "failed update bytes log file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file source name error"
    }
