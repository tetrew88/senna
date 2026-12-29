"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorActiveError
    target = ModMonitorTarget()
    mothers = (MonitorActiveError, ModMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateError",
        "event": "mod monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod monitor active error",
        "classDescription": "class contained all basic information/functinality of a mod monitor active error"
    }
