"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.failedInspectMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectMonitor
    target = MonitorTarget()
    mothers = (MonitorAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "monitorAccessError",
        "event": "failed inspect monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect monitor error"
    }
