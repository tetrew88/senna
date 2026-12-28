"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationInspected
    target = ApplicationTarget()
