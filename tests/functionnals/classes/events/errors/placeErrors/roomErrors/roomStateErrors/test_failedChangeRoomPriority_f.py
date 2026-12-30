"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomPriority
    target = RoomTarget()