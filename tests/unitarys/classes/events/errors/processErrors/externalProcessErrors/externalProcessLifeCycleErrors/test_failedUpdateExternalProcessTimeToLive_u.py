"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedUpdateExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessTimeToLive
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessTimeToLive, ExternalProcessLifeCycleError)
    defaultValues = {
        "eventType": "externalProcessLifeCycleError",
        "event": "failed update external process time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update external process time to live error"
    }
