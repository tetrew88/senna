"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomDescriptionUpdated
    target = RoomTarget()