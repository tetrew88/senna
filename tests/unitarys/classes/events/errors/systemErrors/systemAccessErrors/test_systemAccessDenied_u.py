"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemAccessDenied
    target = SystemTarget()
    mothers = (SystemAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemAccessError",
        "event": "system access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of system access denied error",
        "classDescription": "class contained all basic information/functinality of a system access denied error"
    }
