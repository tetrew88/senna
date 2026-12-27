"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassIdentity
    target = MainClassTarget()
