"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCloned import *
from tests.commons.commonOperationTests_u import *

class Test_userCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the UserCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = UserCloned
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "userLifeCycleEvent",
        "event": "user cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user cloned event",
        "classDescription": "class contained all basic information/functinality of a user cloned event"
    }
