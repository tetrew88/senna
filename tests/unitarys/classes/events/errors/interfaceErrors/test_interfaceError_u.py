"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceError
    target = InterfaceTarget()
    mothers = (InterfaceEvent, ClassError)
    defaultValues = {
        "eventType": "interfaceError",
        "event": "interface error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface error",
        "classDescription": "class contained all basic information/functinality of all interface error of the core"
    }
