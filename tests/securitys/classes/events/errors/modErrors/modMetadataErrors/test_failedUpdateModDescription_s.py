"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModDescription
    target = ModTarget()
