"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCloneRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneRoom
    target = RoomTarget()