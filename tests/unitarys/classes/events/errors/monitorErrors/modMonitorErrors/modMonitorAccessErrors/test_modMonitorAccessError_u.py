"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorAccessError
    target = ModMonitorTarget()
    mothers = (MonitorAccessError, ModMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modMonitorAccessError",
        "event": "mod monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod monitor access error",
        "classDescription": "class contained all basic information/functinality of a mod monitor access error"
    }
