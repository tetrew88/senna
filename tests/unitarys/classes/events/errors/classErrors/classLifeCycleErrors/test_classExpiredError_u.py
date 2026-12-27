"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassExpiredError
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "class expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of class expired error",
        "classDescription": "class contained all basic information/functinality of a class expired error"
    }
