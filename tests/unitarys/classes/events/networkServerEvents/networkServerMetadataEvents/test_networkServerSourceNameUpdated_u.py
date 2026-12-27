"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerSourceNameUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "networkServerMetadataEvent",
        "event": "network server source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server source name updated event",
        "classDescription": "class contained all basic information/functinality of a network server source name updated event"
    }
