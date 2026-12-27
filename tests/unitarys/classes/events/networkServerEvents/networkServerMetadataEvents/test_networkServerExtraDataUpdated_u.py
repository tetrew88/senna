"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerExtraDataUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "networkServerMetadataEvent",
        "event": "network server extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server extra data updated event",
        "classDescription": "class contained all basic information/functinality of a network server extra data updated event"
    }
