"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessNotFound
    target = ExternalProcessTarget()
    mothers = (ProcessNotFound, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "",
        "eventType": "externalProcessOperationError",
        "event": "external process not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of external process not found error",
        "classDescription": "class contained all basic information/functinality of an external process not found error"
    }
