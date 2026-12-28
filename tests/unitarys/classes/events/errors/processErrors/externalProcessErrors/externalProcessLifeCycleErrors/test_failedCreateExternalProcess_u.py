"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCreateExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedCreateProcess, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed create external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create external process error",
        "classDescription": "class contained all basic information/functinality of a failed create external process error"
    }
