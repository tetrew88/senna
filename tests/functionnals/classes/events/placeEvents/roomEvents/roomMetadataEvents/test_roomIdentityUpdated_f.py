"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomIdentityUpdated
    target = RoomTarget()