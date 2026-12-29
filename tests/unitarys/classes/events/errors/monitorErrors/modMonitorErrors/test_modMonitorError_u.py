"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorError
    target = ModMonitorTarget()
    mothers = (ModMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "modMonitorError",
        "event": "mod monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor error",
        "classDescription": "class contained all basic information/functinality of all mod monitor error of the core"
    }
