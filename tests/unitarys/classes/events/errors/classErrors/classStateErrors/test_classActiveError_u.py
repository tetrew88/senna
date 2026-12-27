"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassActiveError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateError",
        "event": "class active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of class active error",
        "classDescription": "class contained all basic information/functinality of a class active error"
    }
