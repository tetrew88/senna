"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedRemoveJsonLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveJsonLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveJsonLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveJsonLogFileTag
    target = JsonLogFileTarget()
    mothers = (FailedRemoveJsonFileTag, FailedRemoveLogFileTag, JsonLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "jsonLogFileTagsError",
        "event": "failed remove json log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove json log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove json log file tag error"
    }
