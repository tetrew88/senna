"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassStateError
    target = MainClassTarget()
    mothers = (ClassStateEvent, ClassError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "classStateError",
        "event": "class state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class state error",
        "classDescription": "class contained all basic information/functinality of all class state error of the core"
    }
