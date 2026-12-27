"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTagAdded
    target = ServerClientTarget()
    mothers = (ServerClientTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "serverClientTagsEvent",
        "event": "server client tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client tag added event",
        "classDescription": "class contained all basic information/functinality of a server client tag added event"
    }
