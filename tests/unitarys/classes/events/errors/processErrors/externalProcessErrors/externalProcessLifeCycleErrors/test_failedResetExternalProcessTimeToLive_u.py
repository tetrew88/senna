"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedResetExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetExternalProcessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetExternalProcessTimeToLive
    target = ExternalProcessTarget()
    mothers = (FailedResetProcessTimeToLive, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed reset external process time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset external process time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset external process time to live error"
    }
