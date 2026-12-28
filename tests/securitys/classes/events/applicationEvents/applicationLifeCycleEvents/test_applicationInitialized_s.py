"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationInitialized
    target = ApplicationTarget()
