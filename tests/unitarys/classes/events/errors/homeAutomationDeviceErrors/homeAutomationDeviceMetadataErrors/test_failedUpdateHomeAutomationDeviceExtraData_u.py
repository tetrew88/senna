"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceExtraData
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMetadataError",
        "event": "failed update home automation device extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device extra data error"
    }
