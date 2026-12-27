"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedRemoveSystemComponent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSystemComponent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemComponent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSystemComponent
    target = SystemTarget()
