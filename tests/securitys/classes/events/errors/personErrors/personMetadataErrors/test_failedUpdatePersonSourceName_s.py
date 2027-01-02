"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonSourceName
    target = PersonTarget()
