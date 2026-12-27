"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientExtraDataUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "networkClientMetadataEvent",
        "event": "network client extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client extra data updated event",
        "classDescription": "class contained all basic information/functinality of a network client extra data updated event"
    }
