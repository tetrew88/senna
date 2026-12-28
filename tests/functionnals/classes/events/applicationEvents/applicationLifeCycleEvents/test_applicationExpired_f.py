"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationExpired
    target = ApplicationTarget()
