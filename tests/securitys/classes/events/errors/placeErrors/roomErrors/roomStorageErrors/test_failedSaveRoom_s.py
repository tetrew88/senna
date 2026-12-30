"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedSaveRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveRoom
    target = RoomTarget()