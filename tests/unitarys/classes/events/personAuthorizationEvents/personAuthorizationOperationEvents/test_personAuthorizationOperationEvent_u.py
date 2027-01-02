"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationOperationEvent
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationEvent,)
    defaultValues = {
        "personAuthorizationAction": "",
        "eventType": "personAuthorizationOperationEvent",
        "event": "person authorization operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization operation event",
        "classDescription": "class contained all basic information/functinality of all person authorization operation event of the core"
    }
