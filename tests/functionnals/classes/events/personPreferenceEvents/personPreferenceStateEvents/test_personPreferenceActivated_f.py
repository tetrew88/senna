"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceActivated
    target = PersonPreferenceTarget()
