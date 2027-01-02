"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceRestartLimitReached import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceRestartLimitReached_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceRestartLimitReached

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceRestartLimitReached
    target = InterfaceTarget()
    mothers = (InterfaceOperationError,)
    defaultValues = {
        "restartCount": 0,
        "restartPeriod": 0.0,
        "interfaceAction": "restart",
        "eventType": "interfaceOperationError",
        "event": "interface restart limit reached",
        "eventCode": 500,
        "eventLevel": 3,
        "description": "instance of interface restart limit reached error",
        "classDescription": "class contained all basic information/functinality of an interface restart limit reached error"
    }
