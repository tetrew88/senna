"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorError
    target = NetworkMonitorTarget()
    mothers = (NetworkMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "networkMonitorError",
        "event": "network monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor error",
        "classDescription": "class contained all basic information/functinality of all network monitor error of the core"
    }
