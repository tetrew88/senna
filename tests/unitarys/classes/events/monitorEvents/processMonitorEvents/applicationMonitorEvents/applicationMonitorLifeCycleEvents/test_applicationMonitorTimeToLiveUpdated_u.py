"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTimeToLiveUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTimeToLiveUpdated, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor time to live updated event"
    }
