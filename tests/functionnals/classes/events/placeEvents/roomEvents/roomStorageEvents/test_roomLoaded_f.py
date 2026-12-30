"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomLoaded
    target = RoomTarget()