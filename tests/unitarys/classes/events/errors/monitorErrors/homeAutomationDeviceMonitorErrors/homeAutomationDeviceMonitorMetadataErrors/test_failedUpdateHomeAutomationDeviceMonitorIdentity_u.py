"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorIdentity
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, HomeAutomationDeviceMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMonitorMetadataError",
        "event": "failed update home automation device monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor identity error"
    }
