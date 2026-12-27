"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassLockedError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateError",
        "event": "class locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of class locked error",
        "classDescription": "class contained all basic information/functinality of a class locked error"
    }
