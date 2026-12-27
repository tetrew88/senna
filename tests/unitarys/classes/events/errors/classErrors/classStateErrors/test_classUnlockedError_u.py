"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassUnlockedError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateError",
        "event": "class unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of class unlocked error",
        "classDescription": "class contained all basic information/functinality of a class unlocked error"
    }
