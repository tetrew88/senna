"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedDeserializePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePlace
    target = PlaceTarget()