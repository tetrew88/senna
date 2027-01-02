"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessTagsEvent
    target = PersonAccessTarget()
    mothers = (ClassTagsEvent, PersonAccessEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "personAccessTagsEvent",
        "event": "person access tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access tags event",
        "classDescription": "class contained all basic information/functinality of a person access tags event"
    }
