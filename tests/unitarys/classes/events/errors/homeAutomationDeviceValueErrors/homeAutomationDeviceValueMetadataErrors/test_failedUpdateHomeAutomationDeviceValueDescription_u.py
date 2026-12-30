"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.failedUpdateHomeAutomationDeviceValueDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceValueDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceValueDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceValueDescription
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "homeAutomationDeviceValueMetadataError",
        "event": "failed update home automation device value description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device value description error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device value description error"
    }
