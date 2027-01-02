"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationDisabled
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization disabled event",
        "classDescription": "class contained all basic information/functinality of a person authorization disabled event"
    }
