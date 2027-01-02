"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceExpiredError
    target = InterfaceTarget()
    mothers = (InterfaceLifeCycleError,)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "interface expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of interface expired error",
        "classDescription": "class contained all basic information/functinality of an interface expired error"
    }
