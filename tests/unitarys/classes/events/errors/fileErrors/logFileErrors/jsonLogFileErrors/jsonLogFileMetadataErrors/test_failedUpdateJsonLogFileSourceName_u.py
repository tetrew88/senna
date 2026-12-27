"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileSourceName
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileSourceName, FailedUpdateLogFileSourceName, JsonLogFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "jsonLogFileMetadataError",
        "event": "failed update json log file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file source name error"
    }
