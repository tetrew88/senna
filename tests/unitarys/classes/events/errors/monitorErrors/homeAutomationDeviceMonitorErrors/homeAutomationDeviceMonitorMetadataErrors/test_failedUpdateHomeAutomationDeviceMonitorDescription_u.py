"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorDescription
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, HomeAutomationDeviceMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "homeAutomationDeviceMonitorMetadataError",
        "event": "failed update home automation device monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor description error"
    }
