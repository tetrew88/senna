"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProcessMonitorCloned
    target = ProcessMonitorTarget()
    mothers = (MonitorCloned, ProcessMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "processMonitorLifeCycleEvent",
        "event": "process monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a process monitor cloned event"
    }
