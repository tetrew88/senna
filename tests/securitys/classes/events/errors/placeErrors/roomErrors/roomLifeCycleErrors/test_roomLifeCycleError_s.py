"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomLifeCycleError
    target = RoomTarget()