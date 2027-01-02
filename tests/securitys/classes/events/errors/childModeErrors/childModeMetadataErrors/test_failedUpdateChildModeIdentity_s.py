"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeIdentity
    target = ChildModeTarget()
