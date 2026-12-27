"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.incompatibleMessageComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleMessageComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleMessageComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleMessageComparison
    target = MessageTarget()
