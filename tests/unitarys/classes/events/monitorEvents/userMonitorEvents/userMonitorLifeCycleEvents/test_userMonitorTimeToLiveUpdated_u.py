"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTimeToLiveUpdated
    target = UserMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, UserMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor time to live updated event"
    }
