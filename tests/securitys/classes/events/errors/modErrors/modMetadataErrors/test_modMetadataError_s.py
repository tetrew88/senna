"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.modMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMetadataError
    target = ModTarget()
