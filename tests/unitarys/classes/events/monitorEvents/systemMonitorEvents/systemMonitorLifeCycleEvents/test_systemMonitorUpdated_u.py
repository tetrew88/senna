"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorUpdated, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor updated event"
    }
