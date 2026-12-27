"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSourceNameUpdated
    target = MessageTarget()
    mothers = (MessageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "messageMetadataEvent",
        "event": "message source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message source name updated event",
        "classDescription": "class contained all basic information/functinality of a message source name updated event"
    }
