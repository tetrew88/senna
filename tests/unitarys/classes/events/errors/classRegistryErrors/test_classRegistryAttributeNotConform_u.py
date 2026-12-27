"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistryAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistryAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistryAttributeNotConform
    target = ClassRegistryTarget()
    mothers = (ClassAttributeNotConform, ClassRegistryError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "classRegistryError",
        "event": "class registry attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of class registry attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a class registry attribute not conform error"
    }
