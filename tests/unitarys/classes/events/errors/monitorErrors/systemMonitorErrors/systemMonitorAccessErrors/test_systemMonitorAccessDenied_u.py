"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.systemMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorAccessDenied
    target = SystemMonitorTarget()
    mothers = (MonitorAccessDenied, SystemMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemMonitorAccessError",
        "event": "system monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of system monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a system monitor access denied error"
    }
