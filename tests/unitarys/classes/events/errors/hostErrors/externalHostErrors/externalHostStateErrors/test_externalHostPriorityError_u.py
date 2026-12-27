"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostPriorityError
    target = ExternalHostTarget()
    mothers = (HostPriorityError, ExternalHostStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "externalHostStateError",
        "event": "external host priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external host priority error",
        "classDescription": "class contained all basic information/functinality of an external host priority error"
    }
