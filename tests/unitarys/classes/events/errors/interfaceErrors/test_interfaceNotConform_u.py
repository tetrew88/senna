"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceNotConform
    target = InterfaceTarget()
    mothers = (ClassNotConform, InterfaceError)
    defaultValues = {
        "eventType": "interfaceError",
        "event": "interface not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of interface not conform error",
        "classDescription": "class contained all basic information/functinality of an interface not conform error"
    }
