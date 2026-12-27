"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassLifeCycleError
    target = MainClassTarget()
    mothers = (ClassLifeCycleEvent, ClassError)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "class life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class life cycle error",
        "classDescription": "class contained all basic information/functinality of all class life cycle error of the core"
    }
