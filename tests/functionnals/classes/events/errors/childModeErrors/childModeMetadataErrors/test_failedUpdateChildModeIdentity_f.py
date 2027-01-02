"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeIdentity
    target = ChildModeTarget()
