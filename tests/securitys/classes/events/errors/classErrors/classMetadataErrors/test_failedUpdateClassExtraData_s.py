"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassExtraData
    target = MainClassTarget()
