"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessActiveError
    target = ExternalProcessTarget()
    mothers = (ProcessActiveError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateError",
        "event": "external process active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external process active error",
        "classDescription": "class contained all basic information/functinality of an external process active error"
    }
