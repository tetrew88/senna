"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassExtraData
    target = MainClassTarget()
