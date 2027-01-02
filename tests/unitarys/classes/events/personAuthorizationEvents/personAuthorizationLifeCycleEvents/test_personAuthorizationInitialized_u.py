"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationInitialized
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleEvent,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization initialized event",
        "classDescription": "class contained all basic information/functinality of a person authorization initialized event"
    }
