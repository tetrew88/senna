"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageCloned import *
from tests.commons.commonOperationTests_u import *

class Test_messageCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the MessageCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = MessageCloned
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "messageLifeCycleEvent",
        "event": "message cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message cloned event",
        "classDescription": "class contained all basic information/functinality of a message cloned event"
    }
