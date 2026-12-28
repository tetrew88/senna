"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessInactiveError
    target = ExternalProcessTarget()
    mothers = (ProcessInactiveError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateError",
        "event": "external process inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external process inactive error",
        "classDescription": "class contained all basic information/functinality of an external process inactive error"
    }
