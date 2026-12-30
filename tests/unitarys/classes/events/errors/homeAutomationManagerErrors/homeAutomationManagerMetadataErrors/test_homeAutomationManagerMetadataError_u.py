"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.homeAutomationManagerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerMetadataError
    target = HomeAutomationManagerTarget()
    mothers = (ClassMetadataError, HomeAutomationManagerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationManagerMetadataError",
        "event": "home automation manager metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager metadata error",
        "classDescription": "class contained all basic information/functinality of all home automation manager metadata error of the core"
    }