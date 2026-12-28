"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessExtraData
    target = ExternalProcessTarget()
