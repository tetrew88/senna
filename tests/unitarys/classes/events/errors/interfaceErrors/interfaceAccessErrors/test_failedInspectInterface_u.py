"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedInspectInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectInterface
    target = InterfaceTarget()
    mothers = (InterfaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "interfaceAccessError",
        "event": "failed inspect interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect interface error",
        "classDescription": "class contained all basic information/functinality of a failed inspect interface error"
    }
