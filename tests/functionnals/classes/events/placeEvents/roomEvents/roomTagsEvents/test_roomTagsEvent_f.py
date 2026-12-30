"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTagsEvent
    target = RoomTarget()