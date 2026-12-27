"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorPriorityError
    target = NetworkMonitorTarget()
    mothers = (MonitorPriorityError, NetworkMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "networkMonitorStateError",
        "event": "network monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of network monitor priority error",
        "classDescription": "class contained all basic information/functinality of a network monitor priority error"
    }
