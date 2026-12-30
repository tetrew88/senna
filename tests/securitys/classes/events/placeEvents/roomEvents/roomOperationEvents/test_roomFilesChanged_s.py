"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomFilesChanged
    target = RoomTarget()