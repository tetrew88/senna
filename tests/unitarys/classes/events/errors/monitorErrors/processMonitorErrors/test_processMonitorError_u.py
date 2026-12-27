"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorError
    target = ProcessMonitorTarget()
    mothers = (ProcessMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "processMonitorError",
        "event": "process monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor error",
        "classDescription": "class contained all basic information/functinality of all process monitor error of the core"
    }
