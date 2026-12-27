"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.failedUpdateEventTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventTags
    target = EventTarget()
    mothers = (EventTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "eventTagsError",
        "event": "failed update event tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event tags error",
        "classDescription": "class contained all basic information/functinality of a failed update event tags error"
    }
