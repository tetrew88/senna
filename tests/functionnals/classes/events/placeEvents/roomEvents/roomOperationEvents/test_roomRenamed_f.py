"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomOperationEvents.roomRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomRenamed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomRenamed
    target = RoomTarget()