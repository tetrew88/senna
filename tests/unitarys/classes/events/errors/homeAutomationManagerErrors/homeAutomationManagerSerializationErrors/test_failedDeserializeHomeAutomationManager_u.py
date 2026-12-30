"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.failedDeserializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationError",
        "event": "failed deserialize home automation manager",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize home automation manager error"
    }