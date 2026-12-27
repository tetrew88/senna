"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemSourceName
    target = SystemTarget()
