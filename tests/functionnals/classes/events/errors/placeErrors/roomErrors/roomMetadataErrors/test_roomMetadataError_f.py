"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.roomMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomMetadataError
    target = RoomTarget()