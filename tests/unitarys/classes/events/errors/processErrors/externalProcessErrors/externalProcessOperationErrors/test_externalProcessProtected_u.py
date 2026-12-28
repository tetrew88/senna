"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessProtected
    target = ExternalProcessTarget()
    mothers = (ProcessProtected, ExternalProcessOperationError)
    defaultValues = {
        "processAction": "",
        "eventType": "externalProcessOperationError",
        "event": "external process protected",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of external process protected error",
        "classDescription": "class contained all basic information/functinality of an external process protected error"
    }
