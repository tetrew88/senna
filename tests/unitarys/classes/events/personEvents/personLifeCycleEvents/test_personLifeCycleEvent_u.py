"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonLifeCycleEvent
    target = PersonTarget()
    mothers = (ClassLifeCycleEvent, PersonEvent)
    defaultValues = {
        "eventType": "personLifeCycleEvent",
        "event": "person life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person life cycle event",
        "classDescription": "class contained all basic information/functinality of a person life cycle event"
    }
