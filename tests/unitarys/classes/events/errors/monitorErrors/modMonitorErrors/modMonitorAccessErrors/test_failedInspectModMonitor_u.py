"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedInspectModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectModMonitor
    target = ModMonitorTarget()
    mothers = (FailedInspectMonitor, ModMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "modMonitorAccessError",
        "event": "failed inspect mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect mod monitor error"
    }
