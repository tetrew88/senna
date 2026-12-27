"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemIdentity
    target = SystemTarget()
