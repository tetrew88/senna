"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileSourceName
    target = LogFileTarget()
    mothers = (FailedUpdateFileSourceName, LogFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "logFileMetadataError",
        "event": "failed update log file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update log file source name error"
    }
