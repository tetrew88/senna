"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedUpdateInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterface
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed update interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface error",
        "classDescription": "class contained all basic information/functinality of a failed update interface error"
    }
