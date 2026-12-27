"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileDescription
    target = LogFileTarget()
    mothers = (FailedUpdateFileDescription, LogFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "logFileMetadataError",
        "event": "failed update log file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file description error",
        "classDescription": "class contained all basic information/functinality of a failed update log file description error"
    }
