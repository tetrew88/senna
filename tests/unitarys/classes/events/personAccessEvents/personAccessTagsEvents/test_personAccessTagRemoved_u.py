"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTagRemoved
    target = PersonAccessTarget()
    mothers = (PersonAccessTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "personAccessTagsEvent",
        "event": "person access tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access tag removed event",
        "classDescription": "class contained all basic information/functinality of a person access tag removed event"
    }
