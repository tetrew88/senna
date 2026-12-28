"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationConformityChecked
    target = ApplicationTarget()
