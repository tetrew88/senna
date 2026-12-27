"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFileDescription
    target = FileTarget()
