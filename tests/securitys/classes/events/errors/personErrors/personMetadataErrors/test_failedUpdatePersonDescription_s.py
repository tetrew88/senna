"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonDescription
    target = PersonTarget()
