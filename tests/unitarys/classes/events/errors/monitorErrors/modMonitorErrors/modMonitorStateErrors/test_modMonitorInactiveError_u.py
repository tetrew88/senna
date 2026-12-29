"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorInactiveError
    target = ModMonitorTarget()
    mothers = (MonitorInactiveError, ModMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateError",
        "event": "mod monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a mod monitor inactive error"
    }
