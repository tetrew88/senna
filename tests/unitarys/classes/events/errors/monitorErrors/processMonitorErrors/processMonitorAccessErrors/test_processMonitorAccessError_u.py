"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorAccessError
    target = ProcessMonitorTarget()
    mothers = (MonitorAccessError, ProcessMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processMonitorAccessError",
        "event": "process monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process monitor access error",
        "classDescription": "class contained all basic information/functinality of a process monitor access error"
    }
