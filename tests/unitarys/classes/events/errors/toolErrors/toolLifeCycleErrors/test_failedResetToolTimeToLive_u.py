"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedResetToolTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetToolTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetToolTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetToolTimeToLive
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed reset tool time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset tool time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset tool time to live error"
    }
