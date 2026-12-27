"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentDescription
    target = SystemComponentTarget()
