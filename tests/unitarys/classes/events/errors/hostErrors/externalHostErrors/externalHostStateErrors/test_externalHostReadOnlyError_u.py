"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostReadOnlyError
    target = ExternalHostTarget()
    mothers = (HostReadOnlyError, ExternalHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateError",
        "event": "external host read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external host read only error",
        "classDescription": "class contained all basic information/functinality of an external host read only error"
    }
