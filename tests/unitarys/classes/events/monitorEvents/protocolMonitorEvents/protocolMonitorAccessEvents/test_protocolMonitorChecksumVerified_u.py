"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProtocolMonitorChecksumVerified
    target = ProtocolMonitorTarget()
    mothers = (MonitorChecksumVerified, ProtocolMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolMonitorAccessEvent",
        "event": "protocol monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor checksum verified event"
    }
