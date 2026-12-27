"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageExtraDataUpdated
    target = MessageTarget()
    mothers = (MessageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "messageMetadataEvent",
        "event": "message extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message extra data updated event",
        "classDescription": "class contained all basic information/functinality of a message extra data updated event"
    }
