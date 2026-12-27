"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedCheckHosts import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHosts_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHosts

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHosts
    target = NetworkMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, NetworkMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "networkMonitorOperationError",
        "event": "failed check hosts",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check hosts error",
        "classDescription": "class contained all basic information/functinality of a failed check hosts error"
    }
