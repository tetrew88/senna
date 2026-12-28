"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessOperationError
    target = ExternalProcessTarget()
    mothers = (ProcessOperationError, ExternalProcessOperationEvent, ExternalProcessError)
    defaultValues = {
        "processAction": "",
        "eventType": "externalProcessOperationError",
        "event": "external process operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process operation error",
        "classDescription": "class contained all basic information/functinality of all external process operation error of the core"
    }
