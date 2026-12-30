"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.roomTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTagsError
    target = RoomTarget()