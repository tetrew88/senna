"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedInitializeRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeRoom
    target = RoomTarget()