"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerIdentity
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "homeAutomationManagerMetadataError",
        "event": "failed update home automation manager identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager identity error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager identity error"
    }