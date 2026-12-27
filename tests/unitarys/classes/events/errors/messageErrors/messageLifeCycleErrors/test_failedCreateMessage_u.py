"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedCreateMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateMessage
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "failed create message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create message error",
        "classDescription": "class contained all basic information/functinality of a failed create message error"
    }
