"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceCloned
    target = PersonPreferenceTarget()
