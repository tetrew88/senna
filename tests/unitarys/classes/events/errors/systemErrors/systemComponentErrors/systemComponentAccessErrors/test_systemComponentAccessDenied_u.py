"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAccessDenied
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemComponentAccessError",
        "event": "system component access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of system component access denied error",
        "classDescription": "class contained all basic information/functinality of a system component access denied error"
    }
