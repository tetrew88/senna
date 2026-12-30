"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTagsUpdated
    target = RoomTarget()