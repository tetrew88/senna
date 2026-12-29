"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorUnlockedError
    target = ModMonitorTarget()
    mothers = (MonitorUnlockedError, ModMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateError",
        "event": "mod monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of mod monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a mod monitor unlocked error"
    }
