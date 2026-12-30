"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.failedUpdateHomeAutomationDeviceSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceSourceName
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "homeAutomationDeviceMetadataError",
        "event": "failed update home automation device source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device source name error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device source name error"
    }
