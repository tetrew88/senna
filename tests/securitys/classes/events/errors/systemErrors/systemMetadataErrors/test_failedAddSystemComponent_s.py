"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedAddSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSystemComponent
    target = SystemTarget()
