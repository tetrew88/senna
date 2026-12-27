"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedUpdateLogFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileTags
    target = LogFileTarget()
    mothers = (FailedUpdateFileTags, LogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "logFileTagsError",
        "event": "failed update log file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update log file tags error"
    }
