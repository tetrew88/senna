"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_userComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserComparisonEvent
    target = UserTarget()
    mothers = (ClassComparisonEvent, UserEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonEvent",
        "event": "user comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user comparison event",
        "classDescription": "class contained all basic information/functinality of a user comparison event"
    }
