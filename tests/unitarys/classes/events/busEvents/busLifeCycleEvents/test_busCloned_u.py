"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busCloned import *
from tests.commons.commonOperationTests_u import *

class Test_busCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the BusCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = BusCloned
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "busLifeCycleEvent",
        "event": "bus cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus cloned event",
        "classDescription": "class contained all basic information/functinality of a bus cloned event"
    }
