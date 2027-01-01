"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = MeasureMonitorChecksumVerified
    target = MeasureMonitorTarget()
    mothers = (MonitorChecksumVerified, MeasureMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "measureMonitorAccessEvent",
        "event": "measure monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a measure monitor checksum verified event"
    }