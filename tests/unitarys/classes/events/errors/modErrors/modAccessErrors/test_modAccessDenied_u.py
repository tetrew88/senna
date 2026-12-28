"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAccessDenied
    target = ModTarget()
    mothers = (ModAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modAccessError",
        "event": "mod access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of mod access denied error",
        "classDescription": "class contained all basic information/functinality of a mod access denied error"
    }
