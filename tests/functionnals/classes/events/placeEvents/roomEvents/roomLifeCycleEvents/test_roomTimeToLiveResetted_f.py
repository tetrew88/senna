"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomTimeToLiveResetted
    target = RoomTarget()