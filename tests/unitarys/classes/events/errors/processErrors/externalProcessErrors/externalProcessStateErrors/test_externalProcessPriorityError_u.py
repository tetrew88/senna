"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessPriorityError
    target = ExternalProcessTarget()
    mothers = (ProcessPriorityError, ExternalProcessStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "externalProcessStateError",
        "event": "external process priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external process priority error",
        "classDescription": "class contained all basic information/functinality of an external process priority error"
    }
