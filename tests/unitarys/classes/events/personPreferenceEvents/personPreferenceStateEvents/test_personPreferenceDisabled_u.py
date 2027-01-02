"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceDisabled
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference disabled event",
        "classDescription": "class contained all basic information/functinality of a person preference disabled event"
    }
