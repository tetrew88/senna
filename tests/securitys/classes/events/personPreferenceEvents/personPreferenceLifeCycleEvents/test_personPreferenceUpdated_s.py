"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceUpdated
    target = PersonPreferenceTarget()
