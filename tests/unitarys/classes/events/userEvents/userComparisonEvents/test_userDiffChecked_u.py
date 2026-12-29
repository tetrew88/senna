"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userComparisonEvents.userDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_userDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the UserDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = UserDiffChecked
    target = UserTarget()
    mothers = (UserComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonEvent",
        "event": "user diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user diff checked event",
        "classDescription": "class contained all basic information/functinality of a user diff checked event"
    }
