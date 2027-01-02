"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceExtraDataUpdated
    target = PersonPreferenceTarget()
