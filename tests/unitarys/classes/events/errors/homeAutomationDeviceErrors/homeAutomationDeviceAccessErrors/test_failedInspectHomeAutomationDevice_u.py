"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.failedInspectHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceAccessError",
        "event": "failed inspect home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed inspect home automation device error"
    }
