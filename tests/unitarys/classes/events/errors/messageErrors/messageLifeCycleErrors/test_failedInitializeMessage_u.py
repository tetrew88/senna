"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedInitializeMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeMessage
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "failed initialize message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize message error",
        "classDescription": "class contained all basic information/functinality of a failed initialize message error"
    }
