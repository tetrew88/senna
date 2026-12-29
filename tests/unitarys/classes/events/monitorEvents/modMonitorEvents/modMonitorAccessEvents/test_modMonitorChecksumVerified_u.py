"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_modMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ModMonitorChecksumVerified
    target = ModMonitorTarget()
    mothers = (MonitorChecksumVerified, ModMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modMonitorAccessEvent",
        "event": "mod monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a mod monitor checksum verified event"
    }
