"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.systemMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorLifeCycleError
    target = SystemMonitorTarget()
    mothers = (MonitorLifeCycleError, SystemMonitorError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "system monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a system monitor life cycle error"
    }
