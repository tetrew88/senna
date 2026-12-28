"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_applicationDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ApplicationDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ApplicationDiffChecked
    target = ApplicationTarget()
    mothers = (ApplicationComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonEvent",
        "event": "application diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application diff checked event",
        "classDescription": "class contained all basic information/functinality of an application diff checked event"
    }
