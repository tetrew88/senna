"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomPriority
    target = RoomTarget()