"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTagRemoved
    target = RoomTarget()