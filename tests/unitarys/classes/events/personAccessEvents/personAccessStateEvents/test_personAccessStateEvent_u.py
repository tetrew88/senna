"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessStateEvent
    target = PersonAccessTarget()
    mothers = (ClassStateEvent, PersonAccessEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAccessStateEvent",
        "event": "person access state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access state event",
        "classDescription": "class contained all basic information/functinality of a person access state event"
    }
