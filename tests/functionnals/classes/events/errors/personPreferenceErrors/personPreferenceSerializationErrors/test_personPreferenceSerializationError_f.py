"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.personPreferenceSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceSerializationError
    target = PersonPreferenceTarget()
