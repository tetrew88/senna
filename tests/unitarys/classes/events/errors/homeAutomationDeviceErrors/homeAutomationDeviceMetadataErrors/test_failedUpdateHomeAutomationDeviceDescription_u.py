"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceDescription
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "homeAutomationDeviceMetadataError",
        "event": "failed update home automation device description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device description error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device description error"
    }
