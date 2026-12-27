"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.incompatibleEventComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleEventComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleEventComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleEventComparison
    target = EventTarget()
