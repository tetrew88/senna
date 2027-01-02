"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceModificationDenied
    target = PersonPreferenceTarget()
