"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorDescriptionUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorDescriptionUpdated, NetworkMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "networkMonitorMetadataEvent",
        "event": "network monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor description updated event"
    }
