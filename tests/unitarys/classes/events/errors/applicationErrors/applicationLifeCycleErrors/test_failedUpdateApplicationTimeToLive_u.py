"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationTimeToLive
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed update application time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update application time to live error"
    }
