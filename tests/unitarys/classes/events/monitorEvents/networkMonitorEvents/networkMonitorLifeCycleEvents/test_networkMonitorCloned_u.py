"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_networkMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = NetworkMonitorCloned
    target = NetworkMonitorTarget()
    mothers = (MonitorCloned, NetworkMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "networkMonitorLifeCycleEvent",
        "event": "network monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a network monitor cloned event"
    }
