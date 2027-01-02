"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceCreated
    target = PersonPreferenceTarget()
