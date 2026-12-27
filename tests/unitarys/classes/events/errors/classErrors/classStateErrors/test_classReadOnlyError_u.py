"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassReadOnlyError
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateError",
        "event": "class read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of class read only error",
        "classDescription": "class contained all basic information/functinality of a class read only error"
    }
