"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceEvent
    target = PersonPreferenceTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "personPreferenceEvent",
        "event": "person preference event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference event",
        "classDescription": "class contained all basic information/functinality of all person preference event of the core"
    }
