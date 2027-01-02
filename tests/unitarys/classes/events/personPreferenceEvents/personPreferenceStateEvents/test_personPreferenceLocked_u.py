"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceLocked
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference locked event",
        "classDescription": "class contained all basic information/functinality of a person preference locked event"
    }
