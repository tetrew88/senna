"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModDescription
    target = ModTarget()
