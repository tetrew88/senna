"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedInitializePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePlace
    target = PlaceTarget()