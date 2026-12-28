"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationCloned
    target = ApplicationTarget()
