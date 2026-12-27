"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileIdentity
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileIdentity, FailedUpdateLogFileIdentity, BytesLogFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "bytesLogFileMetadataError",
        "event": "failed update bytes log file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file identity error"
    }
