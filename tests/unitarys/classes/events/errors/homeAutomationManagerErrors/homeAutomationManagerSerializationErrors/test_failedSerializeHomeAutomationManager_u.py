"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.failedSerializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationError",
        "event": "failed serialize home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed serialize home automation manager error"
    }