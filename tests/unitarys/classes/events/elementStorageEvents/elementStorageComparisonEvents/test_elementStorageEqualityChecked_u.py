"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ElementStorageEqualityChecked
    target = ElementStorageTarget()
    mothers = (ElementStorageComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonEvent",
        "event": "element storage equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage equality checked event",
        "classDescription": "class contained all basic information/functinality of an element storage equality checked event"
    }