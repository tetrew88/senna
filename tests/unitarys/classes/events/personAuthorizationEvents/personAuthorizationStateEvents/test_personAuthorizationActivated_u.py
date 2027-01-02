"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationActivated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization activated event",
        "classDescription": "class contained all basic information/functinality of a person authorization activated event"
    }
