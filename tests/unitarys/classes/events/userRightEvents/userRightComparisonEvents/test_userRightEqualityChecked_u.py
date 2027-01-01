"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userRightEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the UserRightEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = UserRightEqualityChecked
    target = UserRightTarget()
    mothers = (UserRightComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonEvent",
        "event": "user right equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right equality checked event",
        "classDescription": "class contained all basic information/functinality of a user right equality checked event"
    }
