"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_processMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ProcessMonitorChecksumVerified
    target = ProcessMonitorTarget()
    mothers = (MonitorChecksumVerified, ProcessMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processMonitorAccessEvent",
        "event": "process monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a process monitor checksum verified event"
    }
