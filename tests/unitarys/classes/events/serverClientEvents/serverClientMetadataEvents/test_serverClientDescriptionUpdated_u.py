"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientDescriptionUpdated
    target = ServerClientTarget()
    mothers = (ServerClientMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "serverClientMetadataEvent",
        "event": "server client description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client description updated event",
        "classDescription": "class contained all basic information/functinality of a server client description updated event"
    }
