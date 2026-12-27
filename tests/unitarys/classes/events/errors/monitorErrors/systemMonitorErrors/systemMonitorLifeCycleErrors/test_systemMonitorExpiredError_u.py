"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorExpiredError
    target = SystemMonitorTarget()
    mothers = (MonitorExpiredError, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "system monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of system monitor expired error",
        "classDescription": "class contained all basic information/functinality of a system monitor expired error"
    }
