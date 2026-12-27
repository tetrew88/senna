"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageDescriptionUpdated
    target = MessageTarget()
    mothers = (MessageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "messageMetadataEvent",
        "event": "message description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message description updated event",
        "classDescription": "class contained all basic information/functinality of a message description updated event"
    }
