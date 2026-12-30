"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCloned import *
from tests.commons.commonOperationTests_u import *

class Test_roomCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the RoomCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = RoomCloned
    target = RoomTarget()
    mothers = (PlaceCloned, RoomLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "roomLifeCycleEvent",
        "event": "room cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room cloned event",
        "classDescription": "class contained all basic information/functinality of a room cloned event"
    }