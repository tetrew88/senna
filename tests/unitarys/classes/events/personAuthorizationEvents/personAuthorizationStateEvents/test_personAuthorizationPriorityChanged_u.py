"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationPriorityChanged
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization priority changed event",
        "classDescription": "class contained all basic information/functinality of a person authorization priority changed event"
    }
