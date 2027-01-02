"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessComparisonEvents.personAccessComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonAccessComparisonEvent
    target = PersonAccessTarget()
    mothers = (ClassComparisonEvent, PersonAccessEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonEvent",
        "event": "person access comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access comparison event",
        "classDescription": "class contained all basic information/functinality of a person access comparison event"
    }
