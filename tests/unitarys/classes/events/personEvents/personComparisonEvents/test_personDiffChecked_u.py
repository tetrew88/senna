"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PersonDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PersonDiffChecked
    target = PersonTarget()
    mothers = (PersonComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonEvent",
        "event": "person diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person diff checked event",
        "classDescription": "class contained all basic information/functinality of a person diff checked event"
    }
