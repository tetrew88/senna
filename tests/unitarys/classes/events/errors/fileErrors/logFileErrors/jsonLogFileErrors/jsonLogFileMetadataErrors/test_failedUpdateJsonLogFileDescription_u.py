"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileDescription
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileDescription, FailedUpdateLogFileDescription, JsonLogFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "jsonLogFileMetadataError",
        "event": "failed update json log file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file description error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file description error"
    }
