"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedSerializeRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeRoom
    target = RoomTarget()