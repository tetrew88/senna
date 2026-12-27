"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedDisableNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedDisableMonitor, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateError",
        "event": "failed disable network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable network monitor error"
    }
