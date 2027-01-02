"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonPreferenceComparisonEvent
    target = PersonPreferenceTarget()
    mothers = (ClassComparisonEvent, PersonPreferenceEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonEvent",
        "event": "person preference comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference comparison event",
        "classDescription": "class contained all basic information/functinality of a person preference comparison event"
    }
