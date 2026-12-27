"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkMonitorExtraDataUpdated
    target = NetworkMonitorTarget()
    mothers = (MonitorExtraDataUpdated, NetworkMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "networkMonitorMetadataEvent",
        "event": "network monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a network monitor extra data updated event"
    }
