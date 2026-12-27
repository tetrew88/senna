"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientIdentityUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "networkClientMetadataEvent",
        "event": "network client identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client identity updated event",
        "classDescription": "class contained all basic information/functinality of a network client identity updated event"
    }
