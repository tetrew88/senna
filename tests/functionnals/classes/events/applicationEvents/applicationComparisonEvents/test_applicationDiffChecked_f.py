"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationDiffChecked
    target = ApplicationTarget()
