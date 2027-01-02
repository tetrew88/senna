"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonSourceName
    target = PersonTarget()
