"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoom
    target = RoomTarget()