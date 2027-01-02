"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceStateEvent
    target = PersonPreferenceTarget()
    mothers = (ClassStateEvent, PersonPreferenceEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personPreferenceStateEvent",
        "event": "person preference state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference state event",
        "classDescription": "class contained all basic information/functinality of a person preference state event"
    }
