"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostUnlockedError
    target = ExternalHostTarget()
    mothers = (HostUnlockedError, ExternalHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateError",
        "event": "external host unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external host unlocked error",
        "classDescription": "class contained all basic information/functinality of an external host unlocked error"
    }
