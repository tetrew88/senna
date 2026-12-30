"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceIdentity
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMetadataError",
        "event": "failed update home automation device identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device identity error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device identity error"
    }
