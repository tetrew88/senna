"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_messageComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MessageComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MessageComparisonEvent
    target = MessageTarget()
    mothers = (ClassComparisonEvent, MessageEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonEvent",
        "event": "message comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message comparison event",
        "classDescription": "class contained all basic information/functinality of a message comparison event"
    }
