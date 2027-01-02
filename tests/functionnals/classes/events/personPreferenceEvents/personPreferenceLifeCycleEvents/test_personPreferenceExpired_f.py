"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceExpired
    target = PersonPreferenceTarget()
