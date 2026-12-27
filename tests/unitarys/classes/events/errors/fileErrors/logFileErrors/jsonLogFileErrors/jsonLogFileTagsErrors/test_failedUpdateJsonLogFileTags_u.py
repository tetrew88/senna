"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedUpdateJsonLogFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileTags
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileTags, FailedUpdateLogFileTags, JsonLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "jsonLogFileTagsError",
        "event": "failed update json log file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file tags error"
    }
