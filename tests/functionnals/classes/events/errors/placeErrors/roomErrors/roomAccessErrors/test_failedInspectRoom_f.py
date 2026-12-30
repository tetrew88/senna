"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.failedInspectRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectRoom
    target = RoomTarget()