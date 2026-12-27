"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFileIdentity
    target = FileTarget()
