"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTagsUpdated
    target = ServerClientTarget()
    mothers = (ServerClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "serverClientTagsEvent",
        "event": "server client tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client tags updated event",
        "classDescription": "class contained all basic information/functinality of a server client tags updated event"
    }
