"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTagRemoved
    target = RoomTarget()