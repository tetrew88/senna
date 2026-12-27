"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SystemMonitorCloned
    target = SystemMonitorTarget()
    mothers = (MonitorCloned, SystemMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "systemMonitorLifeCycleEvent",
        "event": "system monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a system monitor cloned event"
    }
