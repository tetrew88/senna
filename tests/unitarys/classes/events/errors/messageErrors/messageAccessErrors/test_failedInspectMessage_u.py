"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.failedInspectMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectMessage
    target = MessageTarget()
    mothers = (MessageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "messageAccessError",
        "event": "failed inspect message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect message error",
        "classDescription": "class contained all basic information/functinality of a failed inspect message error"
    }
