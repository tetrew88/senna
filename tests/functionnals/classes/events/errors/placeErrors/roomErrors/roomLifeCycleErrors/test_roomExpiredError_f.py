"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomExpiredError
    target = RoomTarget()