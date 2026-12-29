"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the UserEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = UserEqualityChecked
    target = UserTarget()
    mothers = (UserComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonEvent",
        "event": "user equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user equality checked event",
        "classDescription": "class contained all basic information/functinality of a user equality checked event"
    }
