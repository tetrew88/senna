"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedResetApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetApplicationTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetApplicationTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetApplicationTimeToLive
    target = ApplicationTarget()
    mothers = (ApplicationLifeCycleError,)
    defaultValues = {
        "eventType": "applicationLifeCycleError",
        "event": "failed reset application time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset application time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset application time to live error"
    }
