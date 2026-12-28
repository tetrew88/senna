"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessTimeout import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessTimeout_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessTimeout

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessTimeout
    target = ExternalProcessTarget()
    mothers = (ProcessTimeout, ExternalProcessOperationError)
    defaultValues = {
        "waitedSeconds": 0.0,
        "processAction": "",
        "eventType": "externalProcessOperationError",
        "event": "external process timeout",
        "eventCode": 408,
        "eventLevel": 2,
        "description": "instance of external process timeout error",
        "classDescription": "class contained all basic information/functinality of an external process timeout error"
    }
