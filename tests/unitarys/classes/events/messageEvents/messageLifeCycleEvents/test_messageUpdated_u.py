"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageUpdated
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "eventType": "messageLifeCycleEvent",
        "event": "message updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message updated event",
        "classDescription": "class contained all basic information/functinality of a message updated event"
    }
