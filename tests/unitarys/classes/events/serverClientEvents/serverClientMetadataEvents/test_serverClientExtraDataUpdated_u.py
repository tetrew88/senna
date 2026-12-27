"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientExtraDataUpdated
    target = ServerClientTarget()
    mothers = (ServerClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "serverClientMetadataEvent",
        "event": "server client extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client extra data updated event",
        "classDescription": "class contained all basic information/functinality of a server client extra data updated event"
    }
