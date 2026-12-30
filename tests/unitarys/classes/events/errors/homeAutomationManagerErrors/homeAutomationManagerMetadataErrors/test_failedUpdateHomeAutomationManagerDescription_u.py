"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerDescription
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "homeAutomationManagerMetadataError",
        "event": "failed update home automation manager description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager description error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager description error"
    }