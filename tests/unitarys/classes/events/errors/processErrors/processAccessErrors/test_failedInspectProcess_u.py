"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedInspectProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProcess
    target = ProcessTarget()
    mothers = (ProcessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processAccessError",
        "event": "failed inspect process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect process error",
        "classDescription": "class contained all basic information/functinality of a failed inspect process error"
    }
