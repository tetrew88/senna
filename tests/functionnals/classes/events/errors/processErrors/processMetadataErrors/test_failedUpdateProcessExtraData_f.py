"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessExtraData
    target = ProcessTarget()
