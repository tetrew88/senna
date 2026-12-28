"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAccessError
    target = ModTarget()
    mothers = (ClassAccessError, ModError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modAccessError",
        "event": "mod access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod access error",
        "classDescription": "class contained all basic information/functinality of all mod access error of the core"
    }
