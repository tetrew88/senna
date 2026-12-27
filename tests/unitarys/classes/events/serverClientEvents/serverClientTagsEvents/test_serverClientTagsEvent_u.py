"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTagsEvent
    target = ServerClientTarget()
    mothers = (ClassTagsEvent, ServerClientEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "serverClientTagsEvent",
        "event": "server client tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client tags event",
        "classDescription": "class contained all basic information/functinality of a server client tags event"
    }
