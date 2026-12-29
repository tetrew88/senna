"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorLockedError
    target = ModMonitorTarget()
    mothers = (MonitorLockedError, ModMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateError",
        "event": "mod monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of mod monitor locked error",
        "classDescription": "class contained all basic information/functinality of a mod monitor locked error"
    }
