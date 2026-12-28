"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessError
    target = ExternalProcessTarget()
    mothers = (ExternalProcessEvent, ProcessError)
    defaultValues = {
        "eventType": "externalProcessError",
        "event": "external process error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process error",
        "classDescription": "class contained all basic information/functinality of all external process error of the core"
    }
