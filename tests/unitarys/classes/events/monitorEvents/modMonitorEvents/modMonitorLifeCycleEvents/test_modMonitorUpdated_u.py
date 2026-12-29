"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorUpdated
    target = ModMonitorTarget()
    mothers = (MonitorUpdated, ModMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor updated event",
        "classDescription": "class contained all basic information/functinality of a mod monitor updated event"
    }
