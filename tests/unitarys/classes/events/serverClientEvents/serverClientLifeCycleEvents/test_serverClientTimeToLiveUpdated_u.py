"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTimeToLiveUpdated
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client time to live updated event",
        "classDescription": "class contained all basic information/functinality of a server client time to live updated event"
    }
