"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessExtraData
    target = SennaProcessTarget()
