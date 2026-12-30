"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomMetadataEvents.roomSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomSourceNameUpdated
    target = RoomTarget()