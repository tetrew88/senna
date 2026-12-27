"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedChangeNetworkMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNetworkMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNetworkMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNetworkMonitorPriority
    target = NetworkMonitorTarget()
    mothers = (FailedChangeMonitorPriority, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkMonitorStateError",
        "event": "failed change network monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change network monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change network monitor priority error"
    }
