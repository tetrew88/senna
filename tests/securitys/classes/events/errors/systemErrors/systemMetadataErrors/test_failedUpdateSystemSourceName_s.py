"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemSourceName
    target = SystemTarget()
