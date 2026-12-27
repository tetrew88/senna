"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentExtraData
    target = SystemComponentTarget()
