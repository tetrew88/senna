"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedCloseInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloseInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloseInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloseInterface
    target = InterfaceTarget()
    mothers = (InterfaceOperationError,)
    defaultValues = {
        "interfaceAction": "close",
        "eventType": "interfaceOperationError",
        "event": "failed close interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed close interface error",
        "classDescription": "class contained all basic information/functinality of a failed close interface error"
    }
