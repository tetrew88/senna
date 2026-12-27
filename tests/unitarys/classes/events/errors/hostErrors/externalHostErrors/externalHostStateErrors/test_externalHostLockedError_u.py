"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLockedError
    target = ExternalHostTarget()
    mothers = (HostLockedError, ExternalHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateError",
        "event": "external host locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of external host locked error",
        "classDescription": "class contained all basic information/functinality of an external host locked error"
    }
