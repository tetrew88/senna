"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomModificationDenied
    target = RoomTarget()