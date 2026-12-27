"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedRemoveLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveLogFileTag
    target = LogFileTarget()
    mothers = (FailedRemoveFileTag, LogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "logFileTagsError",
        "event": "failed remove log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove log file tag error"
    }
