"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedRenameRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameRoom
    target = RoomTarget()