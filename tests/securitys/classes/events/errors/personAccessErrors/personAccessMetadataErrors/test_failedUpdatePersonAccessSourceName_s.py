"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessSourceName
    target = PersonAccessTarget()
