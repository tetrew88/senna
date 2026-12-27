"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessage
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "failed update message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message error",
        "classDescription": "class contained all basic information/functinality of a failed update message error"
    }
