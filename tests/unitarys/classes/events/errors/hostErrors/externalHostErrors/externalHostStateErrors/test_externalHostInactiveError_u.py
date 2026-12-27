"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostInactiveError
    target = ExternalHostTarget()
    mothers = (HostInactiveError, ExternalHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateError",
        "event": "external host inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of external host inactive error",
        "classDescription": "class contained all basic information/functinality of an external host inactive error"
    }
