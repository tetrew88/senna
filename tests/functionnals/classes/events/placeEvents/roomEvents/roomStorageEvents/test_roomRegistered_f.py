"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomRegistered
    target = RoomTarget()