"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomDescriptionUpdated
    target = RoomTarget()