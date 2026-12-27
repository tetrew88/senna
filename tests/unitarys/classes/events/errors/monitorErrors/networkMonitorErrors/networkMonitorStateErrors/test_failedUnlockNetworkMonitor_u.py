"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedUnlockNetworkMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockNetworkMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockNetworkMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockNetworkMonitor
    target = NetworkMonitorTarget()
    mothers = (FailedUnlockMonitor, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkMonitorStateError",
        "event": "failed unlock network monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock network monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock network monitor error"
    }
