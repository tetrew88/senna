"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_modMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ModMonitorCloned
    target = ModMonitorTarget()
    mothers = (MonitorCloned, ModMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "modMonitorLifeCycleEvent",
        "event": "mod monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a mod monitor cloned event"
    }
