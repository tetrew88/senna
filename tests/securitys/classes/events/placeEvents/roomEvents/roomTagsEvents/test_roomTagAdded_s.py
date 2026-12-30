"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTagAdded
    target = RoomTarget()