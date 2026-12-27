"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorLifeCycleError
    target = NetworkMonitorTarget()
    mothers = (MonitorLifeCycleError, NetworkMonitorError)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleError",
        "event": "network monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a network monitor life cycle error"
    }
