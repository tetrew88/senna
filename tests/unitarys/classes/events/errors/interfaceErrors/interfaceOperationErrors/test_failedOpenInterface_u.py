"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedOpenInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedOpenInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedOpenInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedOpenInterface
    target = InterfaceTarget()
    mothers = (InterfaceOperationError,)
    defaultValues = {
        "interfaceAction": "open",
        "eventType": "interfaceOperationError",
        "event": "failed open interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed open interface error",
        "classDescription": "class contained all basic information/functinality of a failed open interface error"
    }
