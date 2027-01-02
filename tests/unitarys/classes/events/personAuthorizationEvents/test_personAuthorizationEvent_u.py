"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "personAuthorizationEvent",
        "event": "person authorization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization event",
        "classDescription": "class contained all basic information/functinality of all person authorization event of the core"
    }
