"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationConformityChecked
    target = ApplicationTarget()
