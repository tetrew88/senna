"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedClonePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedClonePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedClonePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedClonePlace
    target = PlaceTarget()