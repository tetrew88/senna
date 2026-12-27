"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemExtraData
    target = SystemTarget()
