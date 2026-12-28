"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedInitializeExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedInitializeProcess, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed initialize external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize external process error",
        "classDescription": "class contained all basic information/functinality of a failed initialize external process error"
    }
