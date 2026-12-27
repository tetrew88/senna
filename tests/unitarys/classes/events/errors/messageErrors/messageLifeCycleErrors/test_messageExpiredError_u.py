"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageExpiredError
    target = MessageTarget()
    mothers = (MessageLifeCycleError,)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "message expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of message expired error",
        "classDescription": "class contained all basic information/functinality of a message expired error"
    }
