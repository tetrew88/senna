"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientLifeCycleEvents.serverClientCloned import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ServerClientCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ServerClientCloned
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "serverClientLifeCycleEvent",
        "event": "server client cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client cloned event",
        "classDescription": "class contained all basic information/functinality of a server client cloned event"
    }
