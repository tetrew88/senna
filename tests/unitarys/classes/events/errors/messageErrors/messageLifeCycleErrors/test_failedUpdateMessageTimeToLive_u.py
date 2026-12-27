"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageTimeToLive
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "failed update message time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update message time to live error"
    }
