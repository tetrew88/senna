"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedRefreshExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedRefreshProcess, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed refresh external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh external process error",
        "classDescription": "class contained all basic information/functinality of a failed refresh external process error"
    }
