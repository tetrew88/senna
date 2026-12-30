"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomActivated
    target = RoomTarget()