"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorConformityChecked
    target = NetworkMonitorTarget()
    mothers = (MonitorConformityChecked, NetworkMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkMonitorStateEvent",
        "event": "network monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a network monitor conformity checked event"
    }
