"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentExtraData
    target = SystemComponentTarget()
