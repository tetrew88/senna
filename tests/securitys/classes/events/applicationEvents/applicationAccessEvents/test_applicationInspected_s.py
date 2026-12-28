"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationInspected
    target = ApplicationTarget()
