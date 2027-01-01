"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userRightDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the UserRightDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = UserRightDiffChecked
    target = UserRightTarget()
    mothers = (UserRightComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonEvent",
        "event": "user right diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right diff checked event",
        "classDescription": "class contained all basic information/functinality of a user right diff checked event"
    }
