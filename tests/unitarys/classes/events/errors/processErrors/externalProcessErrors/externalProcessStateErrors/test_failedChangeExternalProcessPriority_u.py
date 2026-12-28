"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExternalProcessPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExternalProcessPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExternalProcessPriority
    target = ExternalProcessTarget()
    mothers = (FailedChangeProcessPriority, ExternalProcessStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "externalProcessStateError",
        "event": "failed change external process priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change external process priority error",
        "classDescription": "class contained all basic information/functinality of a failed change external process priority error"
    }
