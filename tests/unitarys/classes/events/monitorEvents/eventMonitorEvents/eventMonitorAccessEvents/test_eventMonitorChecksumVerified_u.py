"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = EventMonitorChecksumVerified
    target = EventMonitorTarget()
    mothers = (MonitorChecksumVerified, EventMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "eventMonitorAccessEvent",
        "event": "event monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of an event monitor checksum verified event"
    }
