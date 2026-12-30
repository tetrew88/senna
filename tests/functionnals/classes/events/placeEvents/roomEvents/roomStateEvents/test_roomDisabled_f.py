"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomDisabled
    target = RoomTarget()