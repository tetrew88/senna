"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientComparisonErrors.incompatibleServerClientComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleServerClientComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleServerClientComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleServerClientComparison
    target = ServerClientTarget()
