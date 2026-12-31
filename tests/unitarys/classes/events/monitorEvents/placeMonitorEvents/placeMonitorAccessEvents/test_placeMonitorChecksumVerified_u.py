"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = PlaceMonitorChecksumVerified
    target = PlaceMonitorTarget()
    mothers = (MonitorChecksumVerified, PlaceMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeMonitorAccessEvent",
        "event": "place monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a place monitor checksum verified event"
    }