"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomMetadataEvent
    target = RoomTarget()