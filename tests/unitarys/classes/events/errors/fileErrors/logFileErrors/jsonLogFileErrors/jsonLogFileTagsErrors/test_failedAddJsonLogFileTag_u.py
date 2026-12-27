"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedAddJsonLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddJsonLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddJsonLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddJsonLogFileTag
    target = JsonLogFileTarget()
    mothers = (FailedAddJsonFileTag, FailedAddLogFileTag, JsonLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "jsonLogFileTagsError",
        "event": "failed add json log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add json log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add json log file tag error"
    }
