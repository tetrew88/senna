"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerDescriptionUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "networkServerMetadataEvent",
        "event": "network server description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server description updated event",
        "classDescription": "class contained all basic information/functinality of a network server description updated event"
    }
