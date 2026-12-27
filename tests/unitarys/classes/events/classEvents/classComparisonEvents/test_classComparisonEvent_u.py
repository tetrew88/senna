"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_classComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ClassComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ClassComparisonEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonEvent",
        "event": "class comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class comparison event",
        "classDescription": "class contained all basic information/functinality of a class comparison event"
    }
