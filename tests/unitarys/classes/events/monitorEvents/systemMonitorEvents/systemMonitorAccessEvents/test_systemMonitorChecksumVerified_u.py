"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_systemMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SystemMonitorChecksumVerified
    target = SystemMonitorTarget()
    mothers = (MonitorChecksumVerified, SystemMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemMonitorAccessEvent",
        "event": "system monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a system monitor checksum verified event"
    }
