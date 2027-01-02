"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceOperationEvents.personPreferenceOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceOperationEvent
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceEvent,)
    defaultValues = {
        "personPreferenceAction": "",
        "eventType": "personPreferenceOperationEvent",
        "event": "person preference operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference operation event",
        "classDescription": "class contained all basic information/functinality of all person preference operation event of the core"
    }
