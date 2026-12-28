"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.modTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTagsError
    target = ModTarget()
