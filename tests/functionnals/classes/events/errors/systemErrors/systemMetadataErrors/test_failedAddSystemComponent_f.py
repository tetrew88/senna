"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedAddSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSystemComponent
    target = SystemTarget()
