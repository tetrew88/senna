"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.roomTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTagsError
    target = RoomTarget()