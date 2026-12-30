"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomDisabled
    target = RoomTarget()