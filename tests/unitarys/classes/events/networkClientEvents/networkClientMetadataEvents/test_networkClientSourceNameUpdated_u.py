"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientSourceNameUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "networkClientMetadataEvent",
        "event": "network client source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client source name updated event",
        "classDescription": "class contained all basic information/functinality of a network client source name updated event"
    }
