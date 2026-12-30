"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedInitializeRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeRoom
    target = RoomTarget()