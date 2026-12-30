"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedActivateRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateRoom
    target = RoomTarget()