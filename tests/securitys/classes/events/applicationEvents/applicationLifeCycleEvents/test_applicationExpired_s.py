"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationExpired
    target = ApplicationTarget()
