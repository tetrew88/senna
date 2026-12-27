"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryNotConform
    target = ClassRegistryTarget()
    mothers = (ClassNotConform, ClassRegistryError)
    defaultValues = {
        "eventType": "classRegistryError",
        "event": "class registry not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of class registry not conform error",
        "classDescription": "class contained all basic information/functinality of a class registry not conform error"
    }
