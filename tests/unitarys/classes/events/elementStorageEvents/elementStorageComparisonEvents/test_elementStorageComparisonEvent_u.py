"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ElementStorageComparisonEvent
    target = ElementStorageTarget()
    mothers = (ClassComparisonEvent, ElementStorageEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonEvent",
        "event": "element storage comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage comparison event",
        "classDescription": "class contained all basic information/functinality of an element storage comparison event"
    }