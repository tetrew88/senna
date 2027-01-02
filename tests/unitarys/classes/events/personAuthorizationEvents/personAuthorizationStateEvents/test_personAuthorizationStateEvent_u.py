"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationStateEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassStateEvent, PersonAuthorizationEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization state event",
        "classDescription": "class contained all basic information/functinality of a person authorization state event"
    }
