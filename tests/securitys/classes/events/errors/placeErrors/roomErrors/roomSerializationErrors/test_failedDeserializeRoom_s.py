"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedDeserializeRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeRoom
    target = RoomTarget()