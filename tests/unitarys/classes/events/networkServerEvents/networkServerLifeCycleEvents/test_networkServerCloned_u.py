"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_networkServerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = NetworkServerCloned
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server cloned event",
        "classDescription": "class contained all basic information/functinality of a network server cloned event"
    }
