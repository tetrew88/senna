"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedLockNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedLockMonitor, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateError",
        "event": "failed lock network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock network monitor error"
    }
