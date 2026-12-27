"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassPriorityError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "classStateError",
        "event": "class priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of class priority error",
        "classDescription": "class contained all basic information/functinality of a class priority error"
    }
