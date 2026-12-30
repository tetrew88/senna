"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomStateChanged
    target = RoomTarget()