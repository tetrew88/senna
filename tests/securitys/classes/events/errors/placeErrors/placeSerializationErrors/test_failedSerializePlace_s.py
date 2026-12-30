"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedSerializePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePlace
    target = PlaceTarget()