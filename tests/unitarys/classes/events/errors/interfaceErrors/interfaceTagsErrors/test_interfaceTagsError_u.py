"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceTagsErrors.interfaceTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTagsError
    target = InterfaceTarget()
    mothers = (ClassTagsError, InterfaceError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "interfaceTagsError",
        "event": "interface tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface tags error",
        "classDescription": "class contained all basic information/functinality of all interface tags error of the core"
    }
