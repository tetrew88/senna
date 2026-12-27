"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessExtraData
    target = ProcessTarget()
