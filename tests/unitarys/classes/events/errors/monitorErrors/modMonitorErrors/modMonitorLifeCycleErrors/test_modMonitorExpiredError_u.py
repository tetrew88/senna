"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorExpiredError
    target = ModMonitorTarget()
    mothers = (MonitorExpiredError, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "mod monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of mod monitor expired error",
        "classDescription": "class contained all basic information/functinality of a mod monitor expired error"
    }
