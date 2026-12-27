"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedRemoveEventTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveEventTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveEventTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveEventTag
    target = EventTarget()
    mothers = (EventTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "eventTagsError",
        "event": "failed remove event tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove event tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove event tag error"
    }
