"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightTimeToLiveResetted
    target = UserRightTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (UserRightTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userRightLifeCycleEvent",
        "event": "user right time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a user right time to live resetted event"
    }
