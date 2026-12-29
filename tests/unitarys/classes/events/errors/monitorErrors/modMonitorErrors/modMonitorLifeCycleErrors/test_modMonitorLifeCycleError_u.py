"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorLifeCycleError
    target = ModMonitorTarget()
    mothers = (MonitorLifeCycleError, ModMonitorError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "mod monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a mod monitor life cycle error"
    }
