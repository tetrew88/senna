"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedInspectExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedInspectProcess, ExternalProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "externalProcessAccessError",
        "event": "failed inspect external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect external process error",
        "classDescription": "class contained all basic information/functinality of a failed inspect external process error"
    }
