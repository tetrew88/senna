"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceAttributeNotConform
    target = InterfaceTarget()
    mothers = (ClassAttributeNotConform, InterfaceError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "interfaceError",
        "event": "interface attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of interface attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an interface attribute not conform error"
    }
