"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceLifeCycleErrors.interfaceLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceLifeCycleError
    target = InterfaceTarget()
    mothers = (ClassLifeCycleError, InterfaceError)
    defaultValues = {
        "eventType": "interfaceLifeCycleError",
        "event": "interface life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface life cycle error",
        "classDescription": "class contained all basic information/functinality of all interface life cycle error of the core"
    }
