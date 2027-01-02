"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationChanged
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationEvent,)
    defaultValues = {
        "changedPersonAuthorizationInformation": "",
        "changedPersonAuthorizationState": "",
        "personAuthorizationAction": "changeAccess",
        "eventType": "personAuthorizationOperationEvent",
        "event": "person authorization changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization changed event",
        "classDescription": "class contained all basic information/functinality of a person authorization changed event"
    }
