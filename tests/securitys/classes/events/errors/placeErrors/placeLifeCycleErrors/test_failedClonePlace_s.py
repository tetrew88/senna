"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedClonePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePlace
    target = PlaceTarget()