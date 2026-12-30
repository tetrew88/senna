"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlace
    target = PlaceTarget()