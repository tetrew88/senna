"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomNotConform
    target = RoomTarget()