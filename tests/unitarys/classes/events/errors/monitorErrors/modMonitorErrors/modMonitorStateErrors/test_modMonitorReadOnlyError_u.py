"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorReadOnlyError
    target = ModMonitorTarget()
    mothers = (MonitorReadOnlyError, ModMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateError",
        "event": "mod monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod monitor read only error",
        "classDescription": "class contained all basic information/functinality of a mod monitor read only error"
    }
