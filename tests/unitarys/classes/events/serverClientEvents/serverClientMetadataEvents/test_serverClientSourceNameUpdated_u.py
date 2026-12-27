"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientSourceNameUpdated
    target = ServerClientTarget()
    mothers = (ServerClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "serverClientMetadataEvent",
        "event": "server client source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client source name updated event",
        "classDescription": "class contained all basic information/functinality of a server client source name updated event"
    }
