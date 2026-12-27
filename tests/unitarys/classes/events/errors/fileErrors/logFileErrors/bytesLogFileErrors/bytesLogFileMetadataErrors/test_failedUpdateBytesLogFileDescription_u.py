"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileDescription
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileDescription, FailedUpdateLogFileDescription, BytesLogFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "bytesLogFileMetadataError",
        "event": "failed update bytes log file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file description error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file description error"
    }
