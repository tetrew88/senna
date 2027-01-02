"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationConformityChecked
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization conformity checked event",
        "classDescription": "class contained all basic information/functinality of a person authorization conformity checked event"
    }
