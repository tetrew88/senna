"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeModPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeModPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeModPriority
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "modStateError",
        "event": "failed change mod priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change mod priority error",
        "classDescription": "class contained all basic information/functinality of a failed change mod priority error"
    }
