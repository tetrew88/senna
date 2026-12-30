"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.failedUpdateHomeAutomationDeviceValueExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceValueExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceValueExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceValueExtraData
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceValueMetadataError",
        "event": "failed update home automation device value extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device value extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device value extra data error"
    }
