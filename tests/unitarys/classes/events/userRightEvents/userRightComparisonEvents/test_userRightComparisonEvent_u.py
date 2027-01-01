"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightComparisonEvents.userRightComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_userRightComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserRightComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserRightComparisonEvent
    target = UserRightTarget()
    mothers = (ClassComparisonEvent, UserRightEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonEvent",
        "event": "user right comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right comparison event",
        "classDescription": "class contained all basic information/functinality of a user right comparison event"
    }
