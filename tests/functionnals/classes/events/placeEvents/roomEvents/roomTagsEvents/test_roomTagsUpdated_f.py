"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTagsUpdated
    target = RoomTarget()