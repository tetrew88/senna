"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomExtraDataUpdated
    target = RoomTarget()