"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTimeToLiveResetted
    target = RoomTarget()