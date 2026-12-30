"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.failedSerializeRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeRoom
    target = RoomTarget()