"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_networkMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = NetworkMonitorChecksumVerified
    target = NetworkMonitorTarget()
    mothers = (MonitorChecksumVerified, NetworkMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "networkMonitorAccessEvent",
        "event": "network monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a network monitor checksum verified event"
    }
