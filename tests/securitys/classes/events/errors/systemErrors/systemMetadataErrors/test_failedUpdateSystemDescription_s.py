"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemDescription
    target = SystemTarget()
