"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationModificationDenied
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of person authorization modification denied event",
        "classDescription": "class contained all basic information/functinality of a person authorization modification denied event"
    }
