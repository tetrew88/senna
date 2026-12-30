"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomExtraDataUpdated
    target = RoomTarget()