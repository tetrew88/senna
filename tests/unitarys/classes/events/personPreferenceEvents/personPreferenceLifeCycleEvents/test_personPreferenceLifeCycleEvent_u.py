"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceLifeCycleEvent
    target = PersonPreferenceTarget()
    mothers = (ClassLifeCycleEvent, PersonPreferenceEvent)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference life cycle event",
        "classDescription": "class contained all basic information/functinality of a person preference life cycle event"
    }
