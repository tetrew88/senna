"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceAccessEvent
    target = PersonPreferenceTarget()
    mothers = (ClassAccessEvent, PersonPreferenceEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personPreferenceAccessEvent",
        "event": "person preference access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference access event",
        "classDescription": "class contained all basic information/functinality of a person preference access event"
    }
