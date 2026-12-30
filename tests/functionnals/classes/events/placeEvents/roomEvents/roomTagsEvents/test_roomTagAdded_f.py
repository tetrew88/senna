"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTagAdded
    target = RoomTarget()