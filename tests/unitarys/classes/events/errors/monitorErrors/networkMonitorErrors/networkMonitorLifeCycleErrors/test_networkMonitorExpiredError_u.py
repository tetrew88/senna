"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorExpiredError
    target = NetworkMonitorTarget()
    mothers = (MonitorExpiredError, NetworkMonitorLifeCycleError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "network monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of network monitor expired error",
        "classDescription": "class contained all basic information/functinality of a network monitor expired error"
    }
