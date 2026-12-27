"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTagRemoved
    target = ServerClientTarget()
    mothers = (ServerClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "serverClientTagsEvent",
        "event": "server client tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client tag removed event",
        "classDescription": "class contained all basic information/functinality of a server client tag removed event"
    }
