"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomLifeCycleError
    target = RoomTarget()