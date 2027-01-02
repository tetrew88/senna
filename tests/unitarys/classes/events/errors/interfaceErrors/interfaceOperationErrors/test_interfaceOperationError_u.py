"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceOperationError
    target = InterfaceTarget()
    mothers = (InterfaceOperationEvent, InterfaceError)
    defaultValues = {
        "interfaceAction": "",
        "eventType": "interfaceOperationError",
        "event": "interface operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface operation error",
        "classDescription": "class contained all basic information/functinality of all interface operation error of the core"
    }
