"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedAddEventTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddEventTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddEventTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddEventTag
    target = EventTarget()
    mothers = (EventTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "eventTagsError",
        "event": "failed add event tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add event tag error",
        "classDescription": "class contained all basic information/functinality of a failed add event tag error"
    }
