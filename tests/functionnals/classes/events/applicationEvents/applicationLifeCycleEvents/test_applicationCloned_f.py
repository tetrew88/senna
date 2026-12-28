"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationLifeCycleEvents.applicationCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationCloned
    target = ApplicationTarget()
