"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCloned import *
from tests.commons.commonOperationTests_u import *

class Test_userRightCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the UserRightCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = UserRightCloned
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "userRightLifeCycleEvent",
        "event": "user right cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right cloned event",
        "classDescription": "class contained all basic information/functinality of a user right cloned event"
    }
