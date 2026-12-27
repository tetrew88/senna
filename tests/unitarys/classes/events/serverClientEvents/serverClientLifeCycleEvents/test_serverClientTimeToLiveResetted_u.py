"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTimeToLiveResetted
    target = ServerClientTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ServerClientTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a server client time to live resetted event"
    }
