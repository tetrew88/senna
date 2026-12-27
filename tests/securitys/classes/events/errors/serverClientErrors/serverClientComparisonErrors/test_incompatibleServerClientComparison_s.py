"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.incompatibleServerClientComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleServerClientComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleServerClientComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleServerClientComparison
    target = ServerClientTarget()
