"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessDescription
    target = PersonAccessTarget()
