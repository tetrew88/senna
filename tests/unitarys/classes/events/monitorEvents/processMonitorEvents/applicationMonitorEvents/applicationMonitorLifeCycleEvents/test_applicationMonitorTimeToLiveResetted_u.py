"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTimeToLiveResetted
    target = ApplicationMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProcessMonitorTimeToLiveResetted, ApplicationMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an application monitor time to live resetted event"
    }
