"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedLoadRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadRoom
    target = RoomTarget()