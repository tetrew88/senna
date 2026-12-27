"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedRemoveProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProcessTag
    target = ProcessTarget()
