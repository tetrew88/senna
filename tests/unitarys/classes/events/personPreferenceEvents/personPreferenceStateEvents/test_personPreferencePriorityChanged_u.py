"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferencePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferencePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferencePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferencePriorityChanged
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference priority changed event",
        "classDescription": "class contained all basic information/functinality of a person preference priority changed event"
    }
