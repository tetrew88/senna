"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_classDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ClassDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ClassDiffChecked
    target = MainClassTarget()
    mothers = (ClassComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonEvent",
        "event": "class diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class diff checked event",
        "classDescription": "class contained all basic information/functinality of a class diff checked event"
    }
