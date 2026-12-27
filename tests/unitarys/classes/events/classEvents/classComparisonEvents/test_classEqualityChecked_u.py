"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_classEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ClassEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ClassEqualityChecked
    target = MainClassTarget()
    mothers = (ClassComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonEvent",
        "event": "class equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class equality checked event",
        "classDescription": "class contained all basic information/functinality of a class equality checked event"
    }
