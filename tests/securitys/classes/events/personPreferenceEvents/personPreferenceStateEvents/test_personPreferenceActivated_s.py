"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceActivated
    target = PersonPreferenceTarget()
