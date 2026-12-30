"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomRenamed
    target = RoomTarget()