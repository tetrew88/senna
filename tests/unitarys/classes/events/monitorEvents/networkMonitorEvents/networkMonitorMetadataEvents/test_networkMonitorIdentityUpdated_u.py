"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorIdentityUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorIdentityUpdated, NetworkMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "networkMonitorMetadataEvent",
        "event": "network monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor identity updated event"
    }
