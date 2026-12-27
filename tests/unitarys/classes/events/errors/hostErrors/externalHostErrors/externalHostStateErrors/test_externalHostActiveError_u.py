"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostActiveError
    target = ExternalHostTarget()
    mothers = (HostActiveError, ExternalHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateError",
        "event": "external host active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external host active error",
        "classDescription": "class contained all basic information/functinality of an external host active error"
    }
