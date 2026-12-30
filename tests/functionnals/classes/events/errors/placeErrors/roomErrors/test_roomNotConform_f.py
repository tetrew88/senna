"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomNotConform
    target = RoomTarget()