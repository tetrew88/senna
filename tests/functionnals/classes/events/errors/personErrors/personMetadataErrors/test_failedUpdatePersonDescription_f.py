"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonDescription
    target = PersonTarget()
