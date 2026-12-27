"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryError
    target = ClassRegistryTarget()
    mothers = (ClassRegistryEvent, ClassError)
    defaultValues = {
        "eventType": "classRegistryError",
        "event": "class registry error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class registry error",
        "classDescription": "class contained all basic information/functinality of all class registry error of the core"
    }
