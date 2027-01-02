"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCreateInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateInterface
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed create interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create interface error",
        "classDescription": "class contained all basic information/functinality of a failed create interface error"
    }
