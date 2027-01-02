"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceExtraDataUpdated
    target = PersonPreferenceTarget()
