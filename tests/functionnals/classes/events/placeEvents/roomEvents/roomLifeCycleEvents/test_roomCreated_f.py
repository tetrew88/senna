"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomCreated
    target = RoomTarget()