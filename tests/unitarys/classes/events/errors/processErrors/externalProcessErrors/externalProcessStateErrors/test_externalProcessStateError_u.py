"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStateError
    target = ExternalProcessTarget()
    mothers = (ProcessStateError, ExternalProcessError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalProcessStateError",
        "event": "external process state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process state error",
        "classDescription": "class contained all basic information/functinality of all external process state error of the core"
    }
