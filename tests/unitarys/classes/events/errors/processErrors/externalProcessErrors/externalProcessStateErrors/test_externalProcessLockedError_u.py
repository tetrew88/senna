"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessLockedError
    target = ExternalProcessTarget()
    mothers = (ProcessLockedError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateError",
        "event": "external process locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of external process locked error",
        "classDescription": "class contained all basic information/functinality of an external process locked error"
    }
