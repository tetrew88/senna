"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomUpdated
    target = RoomTarget()