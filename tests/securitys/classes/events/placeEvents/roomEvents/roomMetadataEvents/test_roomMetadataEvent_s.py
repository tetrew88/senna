"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomMetadataEvent
    target = RoomTarget()