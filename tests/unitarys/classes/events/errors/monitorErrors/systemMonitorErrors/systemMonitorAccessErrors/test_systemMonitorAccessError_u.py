"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.systemMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorAccessError
    target = SystemMonitorTarget()
    mothers = (MonitorAccessError, SystemMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemMonitorAccessError",
        "event": "system monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system monitor access error",
        "classDescription": "class contained all basic information/functinality of a system monitor access error"
    }
