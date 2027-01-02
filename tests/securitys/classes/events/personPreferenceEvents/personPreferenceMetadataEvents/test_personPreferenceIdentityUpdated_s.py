"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceIdentityUpdated
    target = PersonPreferenceTarget()
