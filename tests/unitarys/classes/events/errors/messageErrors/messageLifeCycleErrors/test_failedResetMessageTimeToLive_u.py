"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedResetMessageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetMessageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetMessageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetMessageTimeToLive
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "failed reset message time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset message time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset message time to live error"
    }
