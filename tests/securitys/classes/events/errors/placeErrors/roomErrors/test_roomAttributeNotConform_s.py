"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomAttributeNotConform
    target = RoomTarget()