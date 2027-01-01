"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTimeToLiveUpdated
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userRightLifeCycleEvent",
        "event": "user right time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right time to live updated event",
        "classDescription": "class contained all basic information/functinality of a user right time to live updated event"
    }
