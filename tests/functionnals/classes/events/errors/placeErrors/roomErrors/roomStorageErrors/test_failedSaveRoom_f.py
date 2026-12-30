"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.failedSaveRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveRoom
    target = RoomTarget()