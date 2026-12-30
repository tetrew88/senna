"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCloneRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneRoom
    target = RoomTarget()