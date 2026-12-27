"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedRemoveSystemComponent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSystemComponent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSystemComponent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSystemComponent
    target = SystemTarget()
