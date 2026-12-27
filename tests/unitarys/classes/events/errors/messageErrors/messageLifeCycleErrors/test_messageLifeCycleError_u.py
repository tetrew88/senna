"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageLifeCycleError
    target = MessageTarget()
    mothers = (ClassLifeCycleError, MessageError)
    defaultValues = {
        "eventType": "messageLifeCycleError",
        "event": "message life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message life cycle error",
        "classDescription": "class contained all basic information/functinality of all message life cycle error of the core"
    }
