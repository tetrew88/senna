"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedCreatePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePlace
    target = PlaceTarget()