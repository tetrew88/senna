"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTimeToLiveUpdated
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a monitor time to live updated event"
    }
