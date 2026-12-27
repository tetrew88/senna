"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_monitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the MonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = MonitorChecksumVerified
    target = MonitorTarget()
    mothers = (MonitorAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "monitorAccessEvent",
        "event": "monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a monitor checksum verified event"
    }
