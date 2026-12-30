"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFiles import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomFiles_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomFiles

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomFiles
    target = RoomTarget()