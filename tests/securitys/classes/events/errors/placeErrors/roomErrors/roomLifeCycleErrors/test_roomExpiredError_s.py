"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomExpiredError
    target = RoomTarget()