"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_messageDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the MessageDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = MessageDiffChecked
    target = MessageTarget()
    mothers = (MessageComparisonEvent,)
    hiddenAttributes = ("messageContent",)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonEvent",
        "event": "message diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message diff checked event",
        "classDescription": "class contained all basic information/functinality of a message diff checked event"
    }
