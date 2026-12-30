"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedDeserializePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePlace
    target = PlaceTarget()