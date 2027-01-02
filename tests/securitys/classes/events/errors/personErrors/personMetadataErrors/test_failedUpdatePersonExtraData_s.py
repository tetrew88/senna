"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonExtraData
    target = PersonTarget()
