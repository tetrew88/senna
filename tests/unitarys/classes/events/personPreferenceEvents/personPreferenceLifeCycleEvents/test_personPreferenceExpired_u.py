"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceExpired
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleEvent,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleEvent",
        "event": "person preference expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference expired event",
        "classDescription": "class contained all basic information/functinality of a person preference expired event"
    }
