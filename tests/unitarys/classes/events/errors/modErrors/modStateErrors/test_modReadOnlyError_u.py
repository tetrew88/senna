"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModReadOnlyError
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateError",
        "event": "mod read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of mod read only error",
        "classDescription": "class contained all basic information/functinality of a mod read only error"
    }
