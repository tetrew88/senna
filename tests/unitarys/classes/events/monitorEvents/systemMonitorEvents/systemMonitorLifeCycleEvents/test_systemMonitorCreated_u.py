"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorCreated
    target = SystemMonitorTarget()
    mothers = (MonitorCreated, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor created event",
        "classDescription": "class contained all basic information/functinality of a system monitor created event"
    }
