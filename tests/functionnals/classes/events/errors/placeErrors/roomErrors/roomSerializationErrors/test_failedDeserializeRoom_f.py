"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedDeserializeRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeRoom
    target = RoomTarget()