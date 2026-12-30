"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedRenameRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRenameRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRenameRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRenameRoom
    target = RoomTarget()