"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMetadataError
    target = SystemTarget()
