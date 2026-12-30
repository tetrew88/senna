"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomModificationDenied
    target = RoomTarget()