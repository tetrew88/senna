"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserTimeToLiveUpdated
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userLifeCycleEvent",
        "event": "user time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user time to live updated event",
        "classDescription": "class contained all basic information/functinality of a user time to live updated event"
    }
