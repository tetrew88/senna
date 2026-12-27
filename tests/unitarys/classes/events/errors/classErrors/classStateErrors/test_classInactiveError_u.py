"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassInactiveError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateError",
        "event": "class inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of class inactive error",
        "classDescription": "class contained all basic information/functinality of a class inactive error"
    }
