"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProgrammedTaskMonitorChecksumVerified
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorChecksumVerified, ProgrammedTaskMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskMonitorAccessEvent",
        "event": "programmed task monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor checksum verified event"
    }
