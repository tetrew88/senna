"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClassTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassTimeToLive
    target = MainClassTarget()
    mothers = (ClassLifeCycleError,)
    defaultValues = {
        "eventType": "classLifeCycleError",
        "event": "failed update class time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update class time to live error"
    }
