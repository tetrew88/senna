"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCreateRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateRoom
    target = RoomTarget()