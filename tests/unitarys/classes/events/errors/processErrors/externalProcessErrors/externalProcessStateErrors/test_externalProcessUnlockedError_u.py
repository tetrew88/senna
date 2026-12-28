"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessUnlockedError
    target = ExternalProcessTarget()
    mothers = (ProcessUnlockedError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalProcessStateError",
        "event": "external process unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external process unlocked error",
        "classDescription": "class contained all basic information/functinality of an external process unlocked error"
    }
