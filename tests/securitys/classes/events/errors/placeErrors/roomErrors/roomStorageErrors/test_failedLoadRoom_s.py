"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedLoadRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadRoom
    target = RoomTarget()