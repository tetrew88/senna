"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomCreated
    target = RoomTarget()