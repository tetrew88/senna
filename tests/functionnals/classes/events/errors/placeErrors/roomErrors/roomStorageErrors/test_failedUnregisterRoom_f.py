"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedUnregisterRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterRoom
    target = RoomTarget()