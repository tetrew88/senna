"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedCheckRoomConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckRoomConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckRoomConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckRoomConformity
    target = RoomTarget()