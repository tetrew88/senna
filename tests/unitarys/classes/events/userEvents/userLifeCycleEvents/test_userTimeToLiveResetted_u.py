"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTimeToLiveResetted
    target = UserTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (UserTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userLifeCycleEvent",
        "event": "user time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a user time to live resetted event"
    }
