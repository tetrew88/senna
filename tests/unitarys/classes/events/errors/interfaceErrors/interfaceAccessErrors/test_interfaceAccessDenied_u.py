"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.interfaceAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceAccessDenied
    target = InterfaceTarget()
    mothers = (InterfaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "interfaceAccessError",
        "event": "interface access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of interface access denied error",
        "classDescription": "class contained all basic information/functinality of an interface access denied error"
    }
