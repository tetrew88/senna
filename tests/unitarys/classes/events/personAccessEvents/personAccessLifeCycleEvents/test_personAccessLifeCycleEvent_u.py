"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessLifeCycleEvents.personAccessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessLifeCycleEvent
    target = PersonAccessTarget()
    mothers = (ClassLifeCycleEvent, PersonAccessEvent)
    defaultValues = {
        "eventType": "personAccessLifeCycleEvent",
        "event": "person access life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access life cycle event",
        "classDescription": "class contained all basic information/functinality of a person access life cycle event"
    }
