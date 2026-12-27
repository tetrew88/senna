"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassDescription
    target = MainClassTarget()
