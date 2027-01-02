"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.failedCloneInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneInterface
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "failed clone interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone interface error",
        "classDescription": "class contained all basic information/functinality of a failed clone interface error"
    }
