"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomIdentityUpdated
    target = RoomTarget()