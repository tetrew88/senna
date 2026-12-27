"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorSourceNameUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorSourceNameUpdated, NetworkMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "networkMonitorMetadataEvent",
        "event": "network monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor source name updated event"
    }
