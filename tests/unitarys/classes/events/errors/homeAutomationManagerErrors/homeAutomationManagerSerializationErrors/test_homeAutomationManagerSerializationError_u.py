"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.homeAutomationManagerSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerSerializationError
    target = HomeAutomationManagerTarget()
    mothers = (ClassSerializationError, HomeAutomationManagerError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationError",
        "event": "home automation manager serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager serialization error",
        "classDescription": "class contained all basic information/functinality of all home automation manager serialization error of the core"
    }