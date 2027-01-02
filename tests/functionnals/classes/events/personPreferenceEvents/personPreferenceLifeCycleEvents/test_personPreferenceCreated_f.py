"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceCreated
    target = PersonPreferenceTarget()
