"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedInitializePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePlace
    target = PlaceTarget()