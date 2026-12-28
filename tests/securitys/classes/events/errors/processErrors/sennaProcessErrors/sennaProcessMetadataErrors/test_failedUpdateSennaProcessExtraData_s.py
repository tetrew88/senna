"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessExtraData
    target = SennaProcessTarget()
