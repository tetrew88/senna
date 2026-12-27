"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassSourceName
    target = MainClassTarget()
