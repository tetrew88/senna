"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentIdentity
    target = SystemComponentTarget()
