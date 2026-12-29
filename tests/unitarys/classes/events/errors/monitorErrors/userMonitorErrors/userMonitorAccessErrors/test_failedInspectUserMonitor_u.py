"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedInspectUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedInspectMonitor, UserMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userMonitorAccessError",
        "event": "failed inspect user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect user monitor error"
    }
