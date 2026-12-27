"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorError
    target = SystemMonitorTarget()
    mothers = (SystemMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "systemMonitorError",
        "event": "system monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor error",
        "classDescription": "class contained all basic information/functinality of all system monitor error of the core"
    }
