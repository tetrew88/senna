"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.modTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTagsError
    target = ModTarget()
