"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientCloned import *
from tests.commons.commonOperationTests_u import *

class Test_networkClientCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = NetworkClientCloned
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client cloned event",
        "classDescription": "class contained all basic information/functinality of a network client cloned event"
    }
