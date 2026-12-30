"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomTimeToLiveUpdated
    target = RoomTarget()