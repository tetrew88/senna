"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomAttributeNotConform
    target = RoomTarget()