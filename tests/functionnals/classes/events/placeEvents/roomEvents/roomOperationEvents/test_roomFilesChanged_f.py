"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomFilesChanged
    target = RoomTarget()