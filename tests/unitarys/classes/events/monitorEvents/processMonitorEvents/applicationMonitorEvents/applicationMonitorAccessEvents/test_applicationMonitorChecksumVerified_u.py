"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = ApplicationMonitorChecksumVerified
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorChecksumVerified, ApplicationMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationMonitorAccessEvent",
        "event": "application monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of an application monitor checksum verified event"
    }
