"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessExtraData
    target = PersonAccessTarget()
