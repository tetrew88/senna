"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.modMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorAccessDenied
    target = ModMonitorTarget()
    mothers = (MonitorAccessDenied, ModMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modMonitorAccessError",
        "event": "mod monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of mod monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a mod monitor access denied error"
    }
