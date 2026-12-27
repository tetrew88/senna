"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientIdentityUpdated
    target = ServerClientTarget()
    mothers = (ServerClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "serverClientMetadataEvent",
        "event": "server client identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client identity updated event",
        "classDescription": "class contained all basic information/functinality of a server client identity updated event"
    }
