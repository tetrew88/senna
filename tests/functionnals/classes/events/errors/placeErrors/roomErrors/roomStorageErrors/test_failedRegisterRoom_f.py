"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedRegisterRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterRoom
    target = RoomTarget()