"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileIdentity
    target = LogFileTarget()
    mothers = (FailedUpdateFileIdentity, LogFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "logFileMetadataError",
        "event": "failed update log file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update log file identity error"
    }
