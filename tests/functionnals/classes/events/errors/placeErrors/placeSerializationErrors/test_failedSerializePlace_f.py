"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeSerializationErrors.failedSerializePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePlace
    target = PlaceTarget()