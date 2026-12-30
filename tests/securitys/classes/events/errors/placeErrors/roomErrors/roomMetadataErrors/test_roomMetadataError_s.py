"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.roomMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomMetadataError
    target = RoomTarget()