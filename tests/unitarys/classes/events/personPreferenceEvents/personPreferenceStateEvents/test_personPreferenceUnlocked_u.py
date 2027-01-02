"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceUnlocked
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference unlocked event",
        "classDescription": "class contained all basic information/functinality of a person preference unlocked event"
    }
