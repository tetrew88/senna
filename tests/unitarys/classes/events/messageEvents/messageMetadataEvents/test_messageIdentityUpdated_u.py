"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageIdentityUpdated
    target = MessageTarget()
    mothers = (MessageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "messageMetadataEvent",
        "event": "message identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message identity updated event",
        "classDescription": "class contained all basic information/functinality of a message identity updated event"
    }
