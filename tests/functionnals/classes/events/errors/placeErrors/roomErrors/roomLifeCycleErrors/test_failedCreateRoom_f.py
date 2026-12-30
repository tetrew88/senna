"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCreateRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateRoom
    target = RoomTarget()