"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorPriorityError
    target = ModMonitorTarget()
    mothers = (MonitorPriorityError, ModMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "modMonitorStateError",
        "event": "mod monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod monitor priority error",
        "classDescription": "class contained all basic information/functinality of a mod monitor priority error"
    }
