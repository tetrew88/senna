"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFiles import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomFiles_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomFiles

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomFiles
    target = RoomTarget()