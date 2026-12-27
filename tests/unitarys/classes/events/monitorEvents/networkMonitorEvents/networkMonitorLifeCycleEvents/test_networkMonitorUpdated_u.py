"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorUpdated, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor updated event"
    }
