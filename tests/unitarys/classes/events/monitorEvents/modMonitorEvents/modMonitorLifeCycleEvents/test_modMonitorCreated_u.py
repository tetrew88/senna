"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorCreated
    target = ModMonitorTarget()
    mothers = (MonitorCreated, ModMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor created event",
        "classDescription": "class contained all basic information/functinality of a mod monitor created event"
    }
