"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.incompatibleEventComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleEventComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleEventComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleEventComparison
    target = EventTarget()
