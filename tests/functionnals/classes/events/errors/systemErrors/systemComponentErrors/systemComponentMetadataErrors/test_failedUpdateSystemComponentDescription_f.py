"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentDescription
    target = SystemComponentTarget()
