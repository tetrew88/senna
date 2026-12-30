"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorExtraData
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, HomeAutomationDeviceMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMonitorMetadataError",
        "event": "failed update home automation device monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor extra data error"
    }
