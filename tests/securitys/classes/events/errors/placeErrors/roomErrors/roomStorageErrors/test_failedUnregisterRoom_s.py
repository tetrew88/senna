"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedUnregisterRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterRoom
    target = RoomTarget()