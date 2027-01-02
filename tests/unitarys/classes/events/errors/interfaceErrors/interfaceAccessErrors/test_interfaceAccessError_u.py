"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceAccessError
    target = InterfaceTarget()
    mothers = (ClassAccessError, InterfaceError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "interfaceAccessError",
        "event": "interface access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of interface access error",
        "classDescription": "class contained all basic information/functinality of all interface access error of the core"
    }
