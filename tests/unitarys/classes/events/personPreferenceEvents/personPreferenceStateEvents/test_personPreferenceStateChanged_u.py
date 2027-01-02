"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceStateChanged
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference state changed event",
        "classDescription": "class contained all basic information/functinality of a person preference state changed event"
    }
