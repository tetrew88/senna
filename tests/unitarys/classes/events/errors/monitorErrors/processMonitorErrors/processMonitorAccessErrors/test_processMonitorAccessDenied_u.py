"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorAccessDenied
    target = ProcessMonitorTarget()
    mothers = (MonitorAccessDenied, ProcessMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processMonitorAccessError",
        "event": "process monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of process monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a process monitor access denied error"
    }
