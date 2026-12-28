"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessExtraData
    target = ExternalProcessTarget()
