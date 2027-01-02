"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceUpdated
    target = PersonPreferenceTarget()
