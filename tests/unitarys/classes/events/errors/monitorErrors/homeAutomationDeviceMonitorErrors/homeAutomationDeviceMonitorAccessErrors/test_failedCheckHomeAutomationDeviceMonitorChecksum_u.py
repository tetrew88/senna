"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.failedCheckHomeAutomationDeviceMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationDeviceMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationDeviceMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationDeviceMonitorChecksum
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, HomeAutomationDeviceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationDeviceMonitorAccessError",
        "event": "failed check home automation device monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation device monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation device monitor checksum error"
    }
