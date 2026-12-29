"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStateError
    target = ModMonitorTarget()
    mothers = (MonitorStateError, ModMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modMonitorStateError",
        "event": "mod monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor state error",
        "classDescription": "class contained all basic information/functinality of a mod monitor state error"
    }
