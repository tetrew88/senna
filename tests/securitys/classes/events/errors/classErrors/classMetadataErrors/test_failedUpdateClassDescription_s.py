"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassDescription
    target = MainClassTarget()
