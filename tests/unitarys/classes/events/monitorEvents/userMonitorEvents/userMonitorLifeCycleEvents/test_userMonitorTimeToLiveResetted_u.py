"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTimeToLiveResetted
    target = UserMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, UserMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a user monitor time to live resetted event"
    }
