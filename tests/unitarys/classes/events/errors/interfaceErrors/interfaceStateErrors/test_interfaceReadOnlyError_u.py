"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceReadOnlyError
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateError",
        "event": "interface read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of interface read only error",
        "classDescription": "class contained all basic information/functinality of an interface read only error"
    }
