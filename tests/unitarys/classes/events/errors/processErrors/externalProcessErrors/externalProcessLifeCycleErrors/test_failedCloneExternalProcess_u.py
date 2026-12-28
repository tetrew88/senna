"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCloneExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedCloneProcess, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed clone external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone external process error",
        "classDescription": "class contained all basic information/functinality of a failed clone external process error"
    }
