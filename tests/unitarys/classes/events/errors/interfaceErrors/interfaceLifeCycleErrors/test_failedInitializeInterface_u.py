"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedInitializeInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeInterface
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed initialize interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize interface error",
        "classDescription": "class contained all basic information/functinality of a failed initialize interface error"
    }
