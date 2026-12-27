"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventTagsErrors.eventTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTagsError
    target = EventTarget()
    mothers = (ClassTagsError, EventError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "eventTagsError",
        "event": "event tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event tags error",
        "classDescription": "class contained all basic information/functinality of all event tags error of the core"
    }
