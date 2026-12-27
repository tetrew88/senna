"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentActiveError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateError",
        "event": "system component active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system component active error",
        "classDescription": "class contained all basic information/functinality of a system component active error"
    }
