"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessReadOnlyError
    target = ExternalProcessTarget()
    mothers = (ProcessReadOnlyError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalProcessStateError",
        "event": "external process read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external process read only error",
        "classDescription": "class contained all basic information/functinality of an external process read only error"
    }
