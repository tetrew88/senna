"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomSourceNameUpdated
    target = RoomTarget()