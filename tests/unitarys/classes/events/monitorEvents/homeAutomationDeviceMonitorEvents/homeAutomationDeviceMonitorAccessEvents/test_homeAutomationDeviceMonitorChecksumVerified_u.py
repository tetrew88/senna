"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorAccessEvents.homeAutomationDeviceMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = HomeAutomationDeviceMonitorChecksumVerified
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorChecksumVerified, HomeAutomationDeviceMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceMonitorAccessEvent",
        "event": "home automation device monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor checksum verified event"
    }
