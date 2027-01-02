"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationLifeCycleEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassLifeCycleEvent, PersonAuthorizationEvent)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleEvent",
        "event": "person authorization life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization life cycle event",
        "classDescription": "class contained all basic information/functinality of a person authorization life cycle event"
    }
