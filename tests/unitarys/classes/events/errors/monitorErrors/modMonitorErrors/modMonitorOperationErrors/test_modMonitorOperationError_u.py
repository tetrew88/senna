"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.modMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorOperationError
    target = ModMonitorTarget()
    mothers = (MonitorOperationError, ModMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "modMonitorOperationError",
        "event": "mod monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor operation error",
        "classDescription": "class contained all basic information/functinality of a mod monitor operation error"
    }
