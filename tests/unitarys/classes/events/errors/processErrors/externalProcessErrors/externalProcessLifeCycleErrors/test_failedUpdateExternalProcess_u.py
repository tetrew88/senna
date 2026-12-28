"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedUpdateExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcess, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed update external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process error",
        "classDescription": "class contained all basic information/functinality of a failed update external process error"
    }
