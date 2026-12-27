"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientDescriptionUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "networkClientMetadataEvent",
        "event": "network client description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client description updated event",
        "classDescription": "class contained all basic information/functinality of a network client description updated event"
    }
