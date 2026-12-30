"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedCreatePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePlace
    target = PlaceTarget()