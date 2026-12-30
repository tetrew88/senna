"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerExtraData
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "homeAutomationManagerMetadataError",
        "event": "failed update home automation manager extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager extra data error"
    }