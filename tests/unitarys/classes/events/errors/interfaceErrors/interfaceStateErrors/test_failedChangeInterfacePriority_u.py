"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfacePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeInterfacePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeInterfacePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeInterfacePriority
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "interfaceStateError",
        "event": "failed change interface priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change interface priority error",
        "classDescription": "class contained all basic information/functinality of a failed change interface priority error"
    }
