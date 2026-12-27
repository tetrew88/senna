"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileIdentity
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileIdentity, FailedUpdateLogFileIdentity, JsonLogFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "jsonLogFileMetadataError",
        "event": "failed update json log file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file identity error"
    }
