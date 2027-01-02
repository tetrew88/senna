"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationStateChanged
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization state changed event",
        "classDescription": "class contained all basic information/functinality of a person authorization state changed event"
    }
