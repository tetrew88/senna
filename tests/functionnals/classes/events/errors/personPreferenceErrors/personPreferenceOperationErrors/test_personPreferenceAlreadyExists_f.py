"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceAlreadyExists
    target = PersonPreferenceTarget()
