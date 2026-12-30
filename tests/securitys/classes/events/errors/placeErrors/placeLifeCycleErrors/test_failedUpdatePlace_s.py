"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlace
    target = PlaceTarget()