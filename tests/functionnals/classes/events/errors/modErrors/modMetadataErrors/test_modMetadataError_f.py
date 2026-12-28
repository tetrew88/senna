"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.modMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMetadataError
    target = ModTarget()
