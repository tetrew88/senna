"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_messageEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the MessageEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = MessageEqualityChecked
    target = MessageTarget()
    mothers = (MessageComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonEvent",
        "event": "message equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message equality checked event",
        "classDescription": "class contained all basic information/functinality of a message equality checked event"
    }
