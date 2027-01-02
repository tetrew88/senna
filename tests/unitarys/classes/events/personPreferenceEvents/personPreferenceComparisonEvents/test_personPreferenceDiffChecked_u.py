"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_personPreferenceDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = PersonPreferenceDiffChecked
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personPreferenceComparisonEvent",
        "event": "person preference diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference diff checked event",
        "classDescription": "class contained all basic information/functinality of a person preference diff checked event"
    }
