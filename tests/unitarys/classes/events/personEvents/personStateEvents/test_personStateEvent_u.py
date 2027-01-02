"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonStateEvent
    target = PersonTarget()
    mothers = (ClassStateEvent, PersonEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personStateEvent",
        "event": "person state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person state event",
        "classDescription": "class contained all basic information/functinality of a person state event"
    }
