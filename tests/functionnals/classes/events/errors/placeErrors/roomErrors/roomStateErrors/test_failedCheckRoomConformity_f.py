"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedCheckRoomConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRoomConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRoomConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRoomConformity
    target = RoomTarget()