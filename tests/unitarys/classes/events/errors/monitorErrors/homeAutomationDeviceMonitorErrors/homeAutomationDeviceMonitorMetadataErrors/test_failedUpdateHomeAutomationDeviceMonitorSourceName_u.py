"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.failedUpdateHomeAutomationDeviceMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorSourceName
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, HomeAutomationDeviceMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "homeAutomationDeviceMonitorMetadataError",
        "event": "failed update home automation device monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor source name error"
    }
