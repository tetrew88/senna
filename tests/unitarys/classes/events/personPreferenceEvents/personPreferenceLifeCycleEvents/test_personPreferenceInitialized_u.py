"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceInitialized
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference initialized event",
        "classDescription": "class contained all basic information/functinality of a person preference initialized event"
    }
