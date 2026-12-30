"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTimeToLiveUpdated
    target = RoomTarget()