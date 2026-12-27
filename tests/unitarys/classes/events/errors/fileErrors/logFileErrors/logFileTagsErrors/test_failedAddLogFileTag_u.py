"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedAddLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddLogFileTag
    target = LogFileTarget()
    mothers = (FailedAddFileTag, LogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "logFileTagsError",
        "event": "failed add log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add log file tag error"
    }
